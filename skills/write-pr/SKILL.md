---
name: write-pr
description: Draft a pull request body in Greg's preferred style. Use when the user asks to write, draft, or rewrite a PR body or PR description.
---

# Write PR

Write the PR body using the following rules.

## PR context

Use the user-provided context as the source material for the PR body.

If the there's no context or context is not enough to write a specific PR body, inspect the current branch diff, recent commits, issue links, and relevant files before drafting. Do not invent details.

## Repository template

When the repository has `.github/pull_request_template.md`, read it before you draft. The template owns the sections and the fields. A merge script can parse them, so follow these rules:

- Keep every heading of the template, in its order. Do not add headings.
- Write each `Key: value` line at the start of a line. Use no bold, no backticks and no list marker on the key.
- When the template shows alternatives (`a | b | c`), write exactly one of them. Replace each placeholder with a real value.
- Remove every HTML comment. Follow the guidance in each comment before you remove it.
- When a field has no value, write the value that its guidance gives for that case, for example `nothing`. Never leave a field empty or delete it.
- Do not add the Required or Optional sections below. Put the summary bullets in the template's Summary section and the reason in its Why section.

When there is no template, use the Required and Optional sections below. The Do not include and Style rules sections apply in both cases.

## Required sections

- `## Summary`
  - A high level overview of the actual code changes with the general shape, functionality and how it addresses the ticket
  - A dot point list of the main code changes as 1-2 sentences per change
  - Do NOT write implementation details, only the high level of the main points of what was changed.
- `## Why this matters`
  - The reason why the code changes are necessary and what problem they solve

## Optional sections

- `## QA`
  - Include when useful for reviewers.
  - A concise step-by-step guide to get a reviewer to a place where they can test the actual functionality (e.g. navigate here, do this action, use this account/fixture/flag, look for this result), including specific flows, accounts, fixtures, env vars, or data needed to get into the right state to verify the change.
  - Do not include repo/build/verification commands like `npm run ...`, `npx ...`, `yarn ...`, test runners, linters, or type-checkers. Focus purely on manual functional verification steps.

## Do not include

- `## Review`
- `## Validation`
- Generated-artifact or context-file mentions unless they are part of the actual product change.

## Style rules

- Be succinct and clear. Shorter is better
- Write in ASD-STE100 Simplified Technical English
- Load and follow the available skills before drafting:
  - `writing-style`
  - `unslop`
- If any of the skills are not available stop and say so
