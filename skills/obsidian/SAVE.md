# Saving notes for Greg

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

## Save for Greg

Save when Greg asks. Finished work such as video notes stays in chat until then.

**Links.** Keep the pointer and go to the web for the content. Write `areas/<area>/links/<title-slug>.md`, or `resources/<title-slug>.md` when no area fits, with `title`, `url`, `created`, `tags`, `status` (`to-read`, `read`, or `to-revise`), and Greg's own comments in Greg's words. Set `dead: true` when the URL no longer works. A link that serves one project stays in that project's folder.

**Videos.** Write `<title-slug>-<video-id>.md` in its area, or in `resources/` when no area fits. Choose from the content, since titles mislead. Ask Greg before you make a new area. Copy the notes from the chat in full, without chat lines such as delivery status. Frontmatter: `title`, `summary`, `url`, `channel`, `created`, `thread`, `tags`. `summary` is one sentence on what the note teaches. `tags` holds `youtube` and the topics. One message about two unrelated videos becomes two notes.

**Everything else.** Pick the folder by use: an end date means `projects/`, upkeep means `areas/`, proof you may have to show means `records/`, reference means its area, or `resources/` when no area fits. Ask only when two folders fit equally.

**Tags.** Find existing tags with `rg -oN --no-filename -g '!**/records/recovery-codes/**' '^tags: .*' ~/vault`. Reuse them on one line, `tags: [a, b]`.

**Sort the inbox.** When Greg asks, move each `inbox/` note to its folder and add `title`, `created`, and `tags`. Keep Greg's words.
