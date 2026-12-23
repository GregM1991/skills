#!/usr/bin/env python3
"""List agent summaries or save one complete, sourced wiki draft from stdin."""
import argparse
from datetime import datetime
import json
import os
from pathlib import Path
import re
import secrets
import sys
from zoneinfo import ZoneInfo

root = Path.home() / "vault"
inbox = root / "agents/inbox"


def summaries():
    for folder in (root / "wiki", root / "agents"):
        for note in sorted(folder.rglob("*.md")):
            if note.resolve() != note or not note.is_file():
                continue
            with note.open(encoding="utf-8") as stream:
                for line in stream:
                    if line.startswith("summary:"):
                        print(note.relative_to(root), line[8:].strip(), sep="\t")
                        break


def draft(args):
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", args.slug):
        raise SystemExit("Use a lowercase hyphenated slug.")
    if not inbox.is_dir() or inbox.is_symlink():
        raise SystemExit("Missing local agents/inbox directory.")
    day = datetime.now(ZoneInfo("Australia/Sydney")).date().isoformat()
    fields = dict(summary=args.summary, created=day, author=args.author,
                  source=args.source, status="draft", tags=args.tag)
    if any(not value.strip() for value in (args.summary, args.author, args.source)):
        raise SystemExit("Supply a summary, author and source.")
    body = sys.stdin.read().strip()
    if not body:
        raise SystemExit("Supply the draft body on stdin.")
    metadata = "\n".join(f"{key}: {json.dumps(value, ensure_ascii=False)}"
                         for key, value in fields.items())
    path = inbox / f"{day}-{args.slug}-{secrets.token_hex(2)}.md"
    os.umask(0o077)
    with path.open("x", encoding="utf-8") as stream:
        stream.write(f"---\n{metadata}\n---\n\n{body}\n")
    print(path)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("list")
    write = commands.add_parser("draft")
    write.add_argument("slug")
    for key in ("summary", "author", "source"):
        write.add_argument("--" + key, required=True)
    write.add_argument("--tag", action="append", default=[])
    args = parser.parse_args()
    if not all(p.is_dir() and not p.is_symlink() for p in (root / "wiki", root / "agents")):
        parser.error("No local wiki and agents folders. Use gm-home-server.")
    if args.action == "list":
        summaries()
    else:
        draft(args)
