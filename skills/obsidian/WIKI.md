# Record for agents

Write a draft when a finding is durable, applies across projects, and would cost a later agent real time to find again. Knowledge about one repo belongs in that repo's docs.

Check the source first. Keep private chats, credentials, health, family and financial details out of shared drafts. Pipe the complete Markdown body to this skill's script. It sets the Sydney date, writes the frontmatter and creates a unique file under `agents/inbox/` without overwriting an existing note.

```sh
scripts/wiki.py draft topic-slug --summary 'One sentence' --author 'Agent name' --source 'Thread link, path or URL' --tag topic
```

Each file has one writer. To correct another agent's draft, write a new one with `supersedes: "[[old-file]]"`, then set `status: superseded` in the old file.

To promote a draft when Greg asks, check its source, move it to `wiki/<slug>.md`, set `status: reviewed`, and fix the links to it.
