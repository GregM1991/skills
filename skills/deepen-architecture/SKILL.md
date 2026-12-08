---
name: deepen-architecture
description: Run a panel of agents through one architecture deepening in any repo, from picking the candidate to landing it. Takes the panel mode, multi or single.
argument-hint: "multi | single [models]"
disable-model-invocation: true
---

# Deepen architecture

You are the orchestrator of a **panel**: you and two panelists, each starting in a fresh context. The panel picks one deepening candidate, grills it into a design, and sees it implemented, reviewed, simplified and landed. The operator answers at three gates. They often answer from a phone, so keep each message to them short.

## Driven skills

Each step's vocabulary and method come from a skill this one drives. Read each when its step starts:

| Step | Skill |
|---|---|
| 1 | `improve-codebase-architecture` |
| 2 | `grilling` |
| 3 | `implement`, `tdd` |
| 4 | `code-review` |
| 5 | `simplification-review` |

Several of them are user-invoked, so the Skill tool cannot fire them. Read their `SKILL.md` straight from the skills directory: `~/.agents/skills/<name>/`, `~/.claude/skills/<name>/`, or the repo's own `.agents/skills/`. Before step 1, check that all six exist, along with `codebase-design`. If one is missing, name it to the operator and ask whether to go on without it.

Use `codebase-design` terms (module, interface, depth, seam, locality, leverage) and the repo's own domain terms.

## Repo facts

Before step 1, find these facts and write them to `repo.md` in your scratchpad. Every later step reads them from there. Look in `AGENTS.md`, `CLAUDE.md`, the README, the docs folder, the build config (`package.json` scripts, `pyproject.toml`, `Makefile`) and `git remote -v`.

- **Glossary**: the domain glossary (`CONTEXT.md`, `GLOSSARY.md`, or whatever a `CONTEXT-MAP.md` or `GLOSSARY-MAP.md` points to). Where a driven skill names a glossary file, read and update this one.
- **ADRs**: where the repo records its decisions.
- **Decided rules**: a document that says which rules agents may change on their own and which need the operator's yes, such as a policy table in a skill or `AGENTS.md`, or accepted ADRs.
- **Suite**: the full test command, run from the checkout root. Note how to split it if one run can pass your command timeout (test markers, separate unit and integration scripts).
- **Default branch**: usually `main`.
- **Landing**: whether the repo has a git remote, and how changes land there (local fast-forward, or a PR with the repo's PR conventions).

The step is done when every fact has a value or "none", each with the file or command it came from.

## Panel mode

The operator passes the mode as the argument: `$ARGUMENTS`. If it is empty, or names neither `multi` nor `single`, ask which mode before anything else, because it decides every delegation below.

- **multi**: the panelists run on the two providers other than yours that have models available, one model each at high effort. Model diversity is what makes the panel worth its cost. If the harness reaches only your own provider, multi mode cannot run. Say so and offer single.
- **single**: everyone runs on one provider, usually because the others are out of usage. Both panelists run your own model at high effort.

Models the operator names after the mode win over these defaults. When the operator names models (for example "Opus and Fable on high"), those are the panelists whatever their provider. In every mode, every panelist gets the same brief, set out in step 1. Check the panelists' models are available before the first delegation, with whatever the harness offers (on T3, `orchestrator_capabilities`). If one is not, say which and ask. Switching provider or model on your own would change the mode the operator chose.

Assign the roles once and keep them for the thread:

- The **implementer** is a fresh subagent on your own model at high effort, starting in a fresh context with `design.md` as its brief. It is never a panelist or you. Keep it for the thread: it also fixes review findings and applies the accepted simplifications.
- The **reviewer** is a panelist that did not implement, starting in a fresh context. In multi mode, put it on a different provider from the implementer as well.
- The **simplifier** is any model that did not implement. It always starts in a fresh context.

## Steps

### 1. Pick the candidate

Round 1 is independent. Every panelist gets the same brief: run the Explore step of `improve-codebase-architecture`, skip its HTML report, start from the hot spots, and return your candidates with their evidence so the panel can pick the one best candidate. That is the whole brief. You run your own pass on it too, and no panelist sees another's answer yet.

The hot spots come from `git log --oneline` over the last 50 or so commits, weighted toward fix commits and commits that answer review findings. Repeated fixes to the same functions are the strongest signal there is, and one deepening's leftover fix churn often points at the next.

Round 2 is cross-examination. Each panelist gets every candidate, checks each one against the code and git history, and ranks them for "tackle first". Run a round 3 only if the ranks still disagree.

The panel has three votes, yours included. The step is done when all three pick the same candidate, or when two do and you record the third's dissent. Present it to the operator with its recommendation strength, the files, the friction, and any live bug a panelist reproduced. Then wait. This is gate 1.

### 2. Grill with the panel

When the operator says to grill, you run the `grilling` design tree with the panelists in the user's seat. Write each round's frontier as numbered questions with your recommended answers, and save it to `grill-r<N>.md` in your scratchpad. Each panelist checks every answer against the code and says agree or object. Panelists back an objection by reproducing it through the code's real entry point or a test, as far as they can. Settle each disagreement on the evidence before the next round.

Check each decision against the decided rules and ADRs in `repo.md`. A decision that changes a decided rule needs the operator's explicit yes on that item. Ask about it by name. "Looks good" on the whole design does not cover it.

The step is done when the frontier is empty and both panelists have signed off on the full decision record. Write the record to `design.md` in your scratchpad. It holds the design and the commit plan:

- Refactor commits change no behaviour.
- Each bug fix is its own commit, with its failing test written first.

Present the record to the operator and wait. This is gate 2.

### 3. Implement

Branch `deepen/<slug>` from the default branch in the main checkout, where the implementer works and commits. Run the suite from `repo.md` before the first edit so you know what green looks like. If the baseline is already red, tell the operator which tests fail before going on.

The implementer follows `implement` with `tdd` at the seams the design agreed. The operator's yes at gate 2 is the seam confirmation `tdd` asks for. The implementer makes one commit per item in the commit plan. Tell the implementer to stop after the last commit and skip the review that `implement` ends with. Step 4 runs that review with the reviewer.

The step is done when every planned commit is in and the full suite is green.

### 4. Review

The reviewer runs `code-review` with the default branch as the fixed point and `design.md` as the spec. The implementer fixes the confirmed findings in one commit per round. The reviewer then re-checks those fixes.

The fix loop runs at most two rounds. If round 3 would still find new edge cases in the same functions, stop the loop. That churn means the design is missing a rule. Bring it to the operator as a design question, with the edge cases listed.

The step is done when both axes pass, or when the loop stops and the operator has the question.

### 5. Simplify

The simplifier runs `simplification-review` read-only on `<default>..HEAD`. Present its ranked recommendations and exploration tasks to the operator, and wait. This is gate 3.

The implementer applies what the operator accepts, gets the suite green, and commits. The step is done when that commit is in, or when the operator accepts none.

### 6. Land

1. Run the full suite on the branch tip.
2. Run `git log <default>..deepen/<slug>` and check every commit on it came from this thread. Other sessions commit to shared branches. Name any commit you did not make, and ask before landing it.
3. Land it the way `repo.md` says:
   - **No remote**: fast-forward the default branch with `git merge --ff-only deepen/<slug>`, and check it out. If the fast-forward fails because the default branch moved, tell the operator and ask whether to rebase.
   - **Remote**: a push is public, so ask the operator before you push. Then push the branch and open a PR that follows the repo's PR conventions.

The step is done when the default branch points at the branch tip, or the PR is open. Then report:

- the commits, each with one line on what it does;
- the bugs fixed, each with its test;
- the suite count;
- the PR link, if there is one;
- anything held back for the operator's yes.

Offer to delete the local branch.
