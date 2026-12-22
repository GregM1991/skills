---
name: wayfinder-stand-in
description: Work one Wayfinder ticket or the whole frontier. Choose the model that answers for Greg on grilling tickets.
argument-hint: "<map> [<ticket>] [model <name> [in <effort>]]"
disable-model-invocation: true
---

# Wayfinder stand-in

## Invocation

`/wayfinder-stand-in <map> [<ticket>] [model <name> [in <effort>]]`

Use issue numbers or URLs for the map and ticket. Accept plain language for the stand-in model and reasoning effort. Default to the latest Opus and **medium** effort. Changing the model keeps medium effort unless Greg specifies another level.

| Arguments | Scope | Stand-in | Effort |
| --- | --- | --- | --- |
| `<map>` | Whole frontier | Latest Opus | Medium |
| `<map> <ticket> model Astra in medium` | One ticket | Astra | Medium |
| `<map> using Astra` | Whole frontier | Astra | Medium |
| `<map> <ticket> using Astra with high reasoning` | One ticket | Astra | High |

Also accept `--model <model>` and `--effort <level>` independently. Stop on conflicting settings, missing values, extra tickets or unknown options. Never widen the scope on an input error.

## Rules

- Load `wayfinder` and follow "Work through the map", with the changes in this skill. This skill wins where the two disagree.
- Load `wayfinder-scripts` for tracker commands. Keep model and effort instructions out of tracker commands.
- On grilling tickets, grill a separate stand-in until you both agree. The agreed answers are the accepted answers. Research tickets need no stand-in.
- Before claiming a grilling ticket or running the first tick, check the stand-in model and effort. In T3 Code, call `orchestrator_capabilities` once. Match names case-insensitively. Honor any explicit provider, model ID, version, variant and effort. When Greg names a family such as Astra, choose the newest available standard version that supports the requested effort. Use Opus when he omits the family. Prefer the current provider for the same version, then choose among equivalent matches yourself. Do not ask Greg to choose a version or provider. Report the selection. If no match satisfies his explicit settings, stop before claiming anything and explain why. Never switch families or override an explicit choice.
- Use the selected model for every stand-in. In T3 Code, use the matching provider and `target.model` with `delegate_task` when delegation is required. For T3, use the effort option listed for that model in the catalog, such as `target.options.reasoningEffort` for Codex. For a native child, use `reasoning_effort`. If the model lacks medium and Greg omitted the effort, leave the setting unset and tell Greg that the provider default applies.
- Find facts yourself, or with a fact finder. A stand-in decides. It does not do your legwork.
- Skip the ELI5 overview. The final report replaces it.

## One ticket

With a ticket argument, follow only these steps. Never run `tick`, even to resume a session. The one-ticket limit includes research.

1. Read the map and run `frontier <map>`. Match the requested repository and issue number in `frontier`. If the ticket is absent or its type is not `grilling` or `research`, explain why and stop without writes.
2. Check the model and effort for grilling, then run `claim <ticket>` for that ticket alone. Stop if the claim fails.
3. Follow **Action: work** for this ticket alone. Skip reconciliation across tickets. Keep follow-up items in the report. Make no changes to other tickets.
4. After resolution, link the ticket and summarize the decision or research findings in 2 or 3 sentences. Stop. Do not update the fog, create tickets, start a specification or take another ticket.

## Whole frontier

Without a ticket argument, work the whole frontier in one session. This replaces the Wayfinder limit of one ticket per session.

Run `tick <map>` from `wayfinder-scripts`. It claims every grilling and research ticket on the frontier, and leaves prototype and task tickets for Greg. Then it prints one `action`, the tickets for it, and the `next` command. Do the section below for that action. Then run `tick` again. Stop after the report.

The tick keeps the tickets it claimed in its state file. It does not work tickets that Greg claimed before the session.

## Action: work

Use the single claimed ticket or the `tickets` list from the tick.

1. **Research tickets.** Use the research process from `wayfinder`. Record the findings once in step 6. Skip steps 2–5 for research.
2. **Prepare round 1.** For each grilling ticket, load `grilling` and `domain-modeling`. Read the ticket, the resolution comments of closed tickets on the map, and the code the question reaches. Write round 1 in the `grilling` format. Give a recommendation for each question. Put the facts you found above the questions, with file and line references, so the stand-in can check them.
3. **Start the stand-ins.** Start one stand-in for each grilling ticket. Start stand-ins for independent tickets in parallel. Send the brief below, then the ticket context and round 1.
4. **Grill to agreement.** Read each reply. When a fact correction changes a decision, check it in the code. Accept good changes, push back on weak ones, and ask any new question that the reply opens. Send each round to the same child so it keeps its context. Use `t3_thread_send` for a T3 delegate or the native follow-up tool for a native child. **Agreement** means that each question has an answer that you and the stand-in both accept, and no new question is open. Stop rounds only at agreement.
5. **Reconcile across tickets.** Two stand-ins can decide the same value in different ways, for example a retry backoff. When they do, the decision on the ticket that closed first wins, and the later resolution refers to it. When a stand-in amends a closed decision, put a short pointer comment on that closed ticket. When a stand-in finds an item that belongs to another open ticket, post that item on the other ticket as a comment.
6. **Record each resolution.** Write the resolution comment to a file. For grilling, name the model that reviewed the decision for Greg. Write all tracker text in Simplified Technical English with glossary terms. For one ticket, run `resolve <ticket> --map <map> --answer-file <file> --gist "<line>"`. For the whole frontier, use the `resolve` command from `next`. It posts the comment, closes the ticket, and adds the Decisions so far line.

## Action: update-map (whole frontier only)

All tickets of this round are closed. Read the map body again, because other sessions can change it. Rule out of scope with `resolve --out-of-scope`. Update the fog, and add new tickets with `create-tickets`, as `wayfinder` tells. Then run the `tick --map-updated` command that `next` shows.

## Action: report (whole frontier only)

Give Greg 2 or 3 sentences for each grilling ticket in `resolvedThisSession`. Each summary states the accepted and resolved approach. Link each ticket by its name. Then list the tickets in `leftForGreg`, `blocked`, and `claimedElsewhere`, and say which ones need Greg.

## Stand-in brief

Send this text at the top of each stand-in task. Replace `<repo>` and `<map>`.

```
You stand in for Greg, the owner and sole developer of <repo>. A planning agent is grilling you on one Wayfinder decision ticket. Decide as Greg would: favor the simplest design that fully meets the need, deep modules, one canonical home for each rule, and the repo's documented principles.

Rules:
- Read only. Do not edit files, commit, or write to the issue tracker.
- Before you answer, read the repo's AGENTS.md, its design principles, its domain docs and glossaries, the map issue <map>, the ticket, and the resolution comments of the closed map tickets. Inspect the code the questions name. Check the planner's facts against the code and say when one is wrong.
- For each numbered question, answer "Accept", "Reject" or "Change", with your reasons and your alternative when you do not accept. Push back when the recommendation is weak, too complex, or misses a case. Name any branch the planner missed as a new question with your own answer.
- Use glossary terms. Keep the reply compact: no preamble, no file dumps.
```
