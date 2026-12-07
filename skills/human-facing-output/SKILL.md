---
name: human-facing-output
description: Write text that Greg reads on GitHub (an issue body, an issue or PR comment, a PR body) as a short human header with the agent evidence folded below it. Load it before you post.
---

# Human-facing output

Greg reads factory and agent text cold: he did not see the run, and he often reads it hours later. Each text has two parts: a short header for Greg, then the evidence for agents in a folded block.

## Steps

1. Load the `unslop` skill. When it is missing, post nothing and give the missing skill as the cause.
2. Write the [header](#header).
3. Put the evidence below the header in the [evidence block](#evidence-block). Place screenshots and recordings as [Media](#media) says.
4. Apply unslop to all the prose. Keep ASD-STE100 Simplified Technical English: unslop removes AI tells inside it. Keep commands, output, quotes, SHAs and links as they are.
5. Do the cold-reader check. Read the header alone, as a person who did not see the run: it tells what happened, why Greg sees it and what he must do, with no word that he must look up. Then compare the evidence block with your notes: it has each fact. The text is ready when both are true.

## Header

The header comes first and has three parts, in this order. When a script or an agent procedure reads the first line, that line stays first and the header follows it. Keep each line that a script reads at the start of a line, with its exact spelling, in the evidence block too. The `factory` skill gives the lines that its scripts read, and the repository's own docs give the others, such as its PR body template.

1. What happened, in plain words that a reader with no context understands.
2. Why Greg sees it: the run or agent that wrote it and what it picked up, in one line.
3. What Greg must do, as an instruction to him, or "Nothing to do."

Write to Greg as "you". Keep the header to about five sentences. It has no SHAs, file paths, raw `t3-thread://` URIs, run ids, function, variable or command names, or words that only the ticket defines. Say what the code does for the user instead of its name. An issue or PR number is fine when the text says what it is. Explain a glossary term in a few words the first time. A value that Greg must copy, such as the head SHA in `Approved <sha>`, goes on the line that its format gives for it, and never in the header.

Example, from a friction issue:

> The factory's local test server cannot load its demo data, because the test account is not confirmed when the data step runs.
>
> The weekly dogfood run hit this and confirmed the account by hand to continue.
>
> Nothing to do: triage picks it up.

## Evidence block

```markdown
<details><summary>Evidence</summary>

<Reproduction, SHAs, `file:line`, logs, command output, run id, thread links, and the template sections of the task>

</details>
```

- Keep the blank line after the `<summary>` line and before `</details>`, so that GitHub renders the Markdown in the block.
- The block is complete. Folding moves facts and removes none: a later agent works from the block alone.
- A text with no evidence, such as a short triage answer, has no block.

## Media

This section applies to text that has screenshots or recordings. The `factory` skill owns which runs attach them, the privacy check and the upload.

- Put the one screenshot that best shows the problem after the header, outside the evidence block. Its alt text tells Greg what to look at.
- Put each other screenshot in the evidence block. Give each embed its own paragraph.
- A recording has no reference in the text, and the upload adds it at the end, where GitHub shows a player. In the evidence block, write which steps it shows.
