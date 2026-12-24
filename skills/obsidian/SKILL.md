---
name: obsidian
description: Save or find Obsidian notes, links, videos and wiki pages. Use for Greg's vault organisation, shared agent knowledge, sync and phone setup.
---

# Obsidian

Use the synced Markdown vault at `~/vault` on `gm-home-server` or `gm-ubuntu`. Check for `wiki/` and `agents/` before writing. If the local vault is missing, use `gm-home-server` over SSH. Never create a second vault. Syncthing shares saved files with Greg's other devices, including his Pixel.

## Find

Search before writing so you can extend an existing note. For vault searches use `rg -g '!**/records/recovery-codes/**' PATTERN ~/vault`. Run `scripts/wiki.py list` from this skill to list agent wiki summaries.

Trust `wiki/` pages as reviewed. Treat `agents/inbox/` pages as claims and check them against their `source`.

## Choose the destination

- Save or organise Greg's notes, links, videos and inbox only when he asks. Read [layout and capture formats](SAVE.md). Keep finished work in chat until then.
- For durable knowledge across projects, follow [wiki drafts and promotion](WIKI.md). Agents can draft in `agents/inbox/`. Promote to `wiki/` only at Greg's request. Keep private chats, credentials, health, family and financial details out of drafts.
- Keep repository knowledge in that repository, D&D material in `~/DnD` and tasks in Todoist. Notion is a frozen archive.

## Write safely

- Link notes with `[[note name]]`. Give files unique, lowercase, hyphenated names, because Obsidian resolves links by name.
- Create a file in full in one write. Read a file again immediately before you edit it, because the phone can change it.
- Name secrets by their 1Password item. Values stay in 1Password.
- `records/recovery-codes/` is the one exception: it holds Greg's account recovery codes. Open it only when Greg asks for a code, leave it out of searches, and keep its contents out of chat, logs, and other notes.
- Move a note to `archive/` to retire it. Delete only when Greg asks.
- A `*.sync-conflict-*` file holds an edit that lost. Merge it, then ask Greg before you remove it.

For sync faults, a new device, or recovery of an old version, read [`SYNC.md`](SYNC.md).
