#!/usr/bin/env python3
"""Turn reply text into an MP3 with the local Kokoro TTS server.

Reads the text from stdin (or --text), writes one MP3, and prints its
absolute path. Deletes MP3s older than --keep-days from the output folder.

Exit codes: 0 success, 1 bad input, 2 Kokoro unreachable or failed.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path

DEFAULT_URL = os.environ.get("KOKORO_URL", "http://127.0.0.1:8880")
DEFAULT_VOICE = os.environ.get("VOICE_REPLIES_VOICE", "af_heart")
DEFAULT_SPEED = float(os.environ.get("VOICE_REPLIES_SPEED", "1.1"))
DEFAULT_DIR = Path(
    os.environ.get("VOICE_REPLIES_DIR", "~/.local/share/voice-replies")
).expanduser()


def clean_for_speech(text: str) -> str:
    """Strip Markdown that Kokoro would otherwise read aloud or stumble on."""
    text = re.sub(r"```.*?```", "\n", text, flags=re.S)  # fenced code
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", text)  # images
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)  # links keep label
    text = re.sub(r"https?://\S+", " ", text)  # bare URLs
    text = re.sub(r"`([^`]*)`", r"\1", text)  # inline code

    # Headings, bullets, and paragraph ends have no full stop in Markdown.
    # Add one so Kokoro pauses there. Wrapped prose lines join as one sentence.
    blocks: list[str] = []
    para: list[str] = []

    def close(words: list[str]) -> None:
        line = re.sub(r"[*_~]{1,3}", "", " ".join(words))  # emphasis
        line = " ".join(line.split())
        if line:
            blocks.append(line if line[-1] in ".!?:;," else line + ".")

    for line in text.splitlines():
        marker = re.match(r"^\s{0,3}(#{1,6}|[-*+]|\d+[.)])\s+", line)
        if marker or not line.strip():
            close(para)
            para = []
            if marker:
                close([line[marker.end():]])
        else:
            para.append(line)
    close(para)
    return " ".join(blocks)


def prune(folder: Path, keep_days: float) -> None:
    cutoff = time.time() - keep_days * 86400
    for old in folder.glob("*.mp3"):
        try:
            if old.stat().st_mtime < cutoff:
                old.unlink()
        except OSError:
            pass


def synthesize(url: str, text: str, voice: str, speed: float) -> bytes:
    body = json.dumps(
        {
            "model": "kokoro",
            "voice": voice,
            "input": text,
            "response_format": "mp3",
            "speed": speed,
        }
    ).encode()
    req = urllib.request.Request(
        f"{url.rstrip('/')}/v1/audio/speech",
        data=body,
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=180) as resp:
        return resp.read()


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--text", help="text to speak; default reads stdin")
    p.add_argument("--voice", default=DEFAULT_VOICE)
    p.add_argument("--speed", type=float, default=DEFAULT_SPEED)
    p.add_argument("--out-dir", type=Path, default=DEFAULT_DIR)
    p.add_argument("--keep-days", type=float, default=7)
    p.add_argument("--url", default=DEFAULT_URL)
    args = p.parse_args()

    raw = args.text if args.text is not None else sys.stdin.read()
    text = clean_for_speech(raw)
    if not text:
        print("speak.py: no speakable text", file=sys.stderr)
        return 1

    try:
        audio = synthesize(args.url, text, args.voice, args.speed)
    except (urllib.error.URLError, OSError) as exc:
        print(
            f"speak.py: Kokoro at {args.url} failed: {exc}. "
            "If the container is down: docker start kokoro-fastapi-cpu",
            file=sys.stderr,
        )
        return 2
    if len(audio) < 1000:
        print(f"speak.py: Kokoro returned {len(audio)} bytes", file=sys.stderr)
        return 2

    args.out_dir.mkdir(parents=True, exist_ok=True)
    prune(args.out_dir, args.keep_days)
    out = args.out_dir / f"{datetime.now():%Y%m%d-%H%M%S-%f}.mp3"
    out.write_bytes(audio)
    print(out.resolve())
    return 0


if __name__ == "__main__":
    sys.exit(main())
