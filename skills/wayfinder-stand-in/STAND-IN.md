# Stand-in selection

- Before claiming a grilling ticket or running the first tick, check the stand-in model and effort. In T3 Code, call `orchestrator_capabilities` once. Match names case-insensitively. Honor any explicit provider, model ID, version, variant and effort. When Greg names a family such as Astra, choose the newest available standard version that supports the requested effort. Use Opus when he omits the family. Prefer the current provider for the same version, then choose among equivalent matches yourself. Do not ask Greg to choose a version or provider. Report the selection. If no match satisfies his explicit settings, stop before claiming anything and explain why. Never switch families or override an explicit choice.
- Use the selected model for every stand-in. In T3 Code, use the matching provider and `target.model` with `delegate_task` when delegation is required. For T3, use the effort option listed for that model in the catalog, such as `target.options.reasoningEffort` for Codex. For a native child, use `reasoning_effort`. If the model lacks medium and Greg omitted the effort, leave the setting unset and tell Greg that the provider default applies.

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
