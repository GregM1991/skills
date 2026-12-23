---
name: obsidian
description: Save or find Obsidian notes, links, videos and wiki pages. Use for Greg's vault organisation, shared agent knowledge, sync and phone setup.
---

# Obsidian

Use the synced Markdown vault at `~/vault` on `gm-home-server` or `gm-ubuntu`. Check for `wiki/` and `agents/` before writing. If the local vault is missing, use `gm-home-server` over SSH. Never create a second vault. Syncthing shares saved files with Greg's other devices, including his Pixel.

## Layout

The vault follows PARA. Everything that belongs to an area lives in that area: notes, video notes, and links alike. Tags add topics.

| Folder | Holds | Who writes |
|---|---|---|
| `inbox/` | Unsorted captures, mostly from the phone | Greg, or an agent Greg asks |
| `projects/` | Active work with an end | Greg, or an agent Greg asks |
| `projects/planned/` | Projects to build later, and app ideas | Greg, or an agent Greg asks |
| `areas/<area>/` | Ongoing parts of life: `software-engineering`, `family`, `home`, `health`, `piano`, `cooking`, `travel` | Greg, or an agent Greg asks |
| `areas/software-engineering/ai/` | Everything on AI and coding agents, in one flat folder | Greg, or an agent Greg asks |
| `areas/<area>/links/` | The area's saved web links, one note each | An agent Greg asks |
| `resources/` | Links and reference notes with no area | Greg, or an agent Greg asks |
| `records/` | Proof and paperwork: `taxes`, `medical`, `certificates`, `home`, `recovery-codes` | Greg, or an agent Greg asks |
| `archive/` | Inactive items from all the above | Greg, or an agent Greg asks |
| `agents/inbox/` | Agent wiki drafts | Any agent |
| `wiki/` | Agent wiki pages that were reviewed | Greg, or an agent Greg asks to promote a draft |

Attachments go in `files/` beside their note. Each `areas/<area>/<area>.md` lists its folder through Base blocks, and `ai.md` groups AI notes by topic tag: `agent-workflow`, `code-review`, `ai-models`, `agent-tools`, `ai-ui`, `dev-career`. Add a section there for a new AI topic. `resources/links.base` and `resources/videos.base` list every link and every note tagged `youtube`.

These live elsewhere. D&D is in `~/DnD`. Tasks are in Todoist. Notion is a frozen archive: read it when Greg asks, and write new material here.

## Find

Search before writing so you can extend an existing note. For vault searches use `rg -g '!**/records/recovery-codes/**' PATTERN ~/vault`. Run `scripts/wiki.py list` from this skill to list agent wiki summaries.

Trust `wiki/` pages as reviewed. Treat `agents/inbox/` pages as claims and check them against their `source`.

## Save for Greg

Save when Greg asks. Finished work such as video notes stays in chat until then.

**Links.** Keep the pointer and go to the web for the content. Write `areas/<area>/links/<title-slug>.md`, or `resources/<title-slug>.md` when no area fits, with `title`, `url`, `created`, `tags`, `status` (`to-read`, `read`, or `to-revise`), and Greg's own comments in Greg's words. Set `dead: true` when the URL no longer works. A link that serves one project stays in that project's folder.

**Videos.** Write `<title-slug>-<video-id>.md` in its area, or in `resources/` when no area fits. Choose from the content, since titles mislead. Ask Greg before you make a new area. Copy the notes from the chat in full, without chat lines such as delivery status. Frontmatter: `title`, `summary`, `url`, `channel`, `created`, `thread`, `tags`. `summary` is one sentence on what the note teaches. `tags` holds `youtube` and the topics. One message about two unrelated videos becomes two notes.

**Everything else.** Pick the folder by use: an end date means `projects/`, upkeep means `areas/`, proof you may have to show means `records/`, reference means its area, or `resources/` when no area fits. Ask only when two folders fit equally.

**Tags.** Find existing tags with `rg -oN --no-filename -g '!**/records/recovery-codes/**' '^tags: .*' ~/vault`. Reuse them on one line, `tags: [a, b]`.

**Sort the inbox.** When Greg asks, move each `inbox/` note to its folder and add `title`, `created`, and `tags`. Keep Greg's words.

## Record for agents

Write a draft when a finding is durable, applies across projects, and would cost a later agent real time to find again. Knowledge about one repo belongs in that repo's docs.

Check the source first. Keep private chats, credentials, health, family and financial details out of shared drafts. Pipe the complete Markdown body to this skill's script. It sets the Sydney date, writes the frontmatter and creates a unique file under `agents/inbox/` without overwriting an existing note.

```sh
scripts/wiki.py draft topic-slug --summary 'One sentence' --author 'Agent name' --source 'Thread link, path or URL' --tag topic
```

Each file has one writer. To correct another agent's draft, write a new one with `supersedes: "[[old-file]]"`, then set `status: superseded` in the old file.

To promote a draft when Greg asks, check its source, move it to `wiki/<slug>.md`, set `status: reviewed`, and fix the links to it.

## Write safely

- Link notes with `[[note name]]`. Give files unique, lowercase, hyphenated names, because Obsidian resolves links by name.
- Create a file in full in one write. Read a file again immediately before you edit it, because the phone can change it.
- Name secrets by their 1Password item. Values stay in 1Password.
- `records/recovery-codes/` is the one exception: it holds Greg's account recovery codes. Open it only when Greg asks for a code, leave it out of searches, and keep its contents out of chat, logs, and other notes.
- Move a note to `archive/` to retire it. Delete only when Greg asks.
- A `*.sync-conflict-*` file holds an edit that lost. Merge it, then ask Greg before you remove it.

For sync faults, a new device, or recovery of an old version, read [`SYNC.md`](SYNC.md).
