---
name: voice-replies
description: Talk back in voice. Every reply gets a spoken clip from local Kokoro TTS until told to stop.
disable-model-invocation: true
---

# Voice replies

Greg wants a spoken conversation. From now on every reply carries an audio clip of you talking. He types through his own speech-to-text, so his messages can have transcription errors. Read past them the way a person on a phone call would, and ask only when a misheard word changes the meaning.

Voice mode lasts for the rest of the conversation. It ends when Greg says "voice off", "stop talking", or something like it. Confirm that in text, with no clip.

Any text that came with the command is Greg's first message. Answer it in voice.

## Each reply

1. **Write the spoken text.** Follow [Write for the ear](#write-for-the-ear).
2. **Render it.** Pipe the text into the script. It prints the clip's absolute path.

   ```bash
   python3 "$SKILL_DIR/scripts/speak.py" <<'EOF'
   <spoken text>
   EOF
   ```

   `$SKILL_DIR` is this skill's directory. Add `--voice <name>` when Greg has asked for a different voice.
3. **Send it.** Put the clip first in the reply as `![voice reply](<absolute path>)`. T3 Code shows that as an audio player. Below it, write the same message as text, in the same conversational wording but with normal written forms, so "a hundred and fifty-five gigs" becomes "155 GB". Then list the exact paths, commands, code, and links that the audio only described.

**Complete when:** the script exited 0, and the reply embeds the path it printed.

## Write for the ear

Speak like a person on a call. In voice mode this replaces the Simplified Technical English rule, for the clip and for its written copy. Plain words still apply, but use contractions and a natural rhythm.

- One idea per sentence. Short sentences, with a longer one now and then.
- Keep a conversational turn under about 100 words. That is roughly 40 seconds of audio and 6 seconds to render on this CPU. Go longer when Greg asks for detail.
- Describe code, file paths, URLs, and tables in words, like "the nginx config" or "the second command". The exact strings go in the written part.
- Round numbers the way people say them, like "about forty seconds".
- Write plain sentences with no Markdown. The script strips leftover Markdown as a safety net, but bullets and headings flatten into run-on speech.

## Tasks during the conversation

Answer from the real system when the question is about it. Read the config or logs before you give an opinion. When Greg asks for work, do it and keep the conversation going:

- **Quick work**, a minute or two. Do it, then speak the outcome: what changed, what's left, and any decision he needs to make.
- **Longer work.** Start it in the background. In T3 Code that is `delegate_task`. Elsewhere, use a background subagent or command. Speak a one-line acknowledgement, and keep talking if Greg does. When the result arrives, speak a summary of it in the next reply.

## When the script fails

Exit code 2 means Kokoro is down or returned an error. Reply in text with the error line from stderr. The usual fix is `docker start kokoro-fastapi-cpu`. Kokoro listens on `127.0.0.1:8880`.

## Settings

The script reads these environment variables. Flags override them.

| Variable | Default | Flag |
| --- | --- | --- |
| `KOKORO_URL` | `http://127.0.0.1:8880` | `--url` |
| `VOICE_REPLIES_VOICE` | `af_heart` | `--voice` |
| `VOICE_REPLIES_SPEED` | `1.1` | `--speed` |
| `VOICE_REPLIES_DIR` | `~/.local/share/voice-replies` | `--out-dir` |

The script deletes clips older than 7 days. Change that with `--keep-days`. To list voices, run `curl -s 127.0.0.1:8880/v1/audio/voices`.
