---
name: workflow-review-passes
description: How Review finds and confirms findings — two find passes that do not see each other and read the diff in different orders, then one verify pass that keeps only the findings the code confirms.
tags: [workflow, review, quality]
stability: experimental
---

# Workflow — Review passes

Contents: Mode · Find · Verify · Models · Report lines · Prohibited

`workflow/review.md` owns the target, the checks, severity, and the finding
format. This file decides how often the change is read and which findings
reach the report. One reader misses what a second, blind reader catches; a
separate check removes the findings the code does not support.

## Mode

- **Dual** (default): two find passes by fresh agents, then one verify pass.
- **Single**: one find pass, then the verify pass, both in this session. Run
  single when any of these holds, and write the reason under **Not checked**
  as `Second pass: not run — <reason>`:
  - the target project's `AGENTS.md` contains `Compforge review passes: single`;
  - the diff has more than 1,000 changed lines, added plus deleted, lockfiles
    and generated files excluded;
  - the request that started this review asks for single mode (Crucible's
    independent review, a FuseForge track);
  - the harness cannot start an agent here.

## Find

Start two fresh agents in one message, without edit tools when the harness has
such an agent. Give each the target, the base commit, the path of
`workflow/review.md`, and this section, and nothing else: not your reasoning,
not the other finder's result.

- **Finder A** reads the changed files in diff order.
- **Finder B** reads the tests first, then the files they cover, then the
  rest in reverse diff order.

Each finder follows `workflow/review.md` from Read before judging through
Severity and returns candidate findings in its finding format, each with the
line that proves it, plus the files it opened and the checks it could not run.
It returns `none` when it finds nothing. It writes no report and starts no
agents.

## Verify

Merge the two lists: candidates that name the same defect at the same place
become one. Then start one more fresh agent, without edit tools when the harness
has one, with the target, the base commit, `workflow/review.md`, and the merged
list. In single mode this session verifies its own list the same way.

For each candidate, open the cited line at the base commit and the code it
calls or is called by, and decide:

- **confirmed** — the code shows the stated condition and impact; set the
  severity by the review's table, which may differ from the finder's;
- **rejected** — the code does not show it, the defect existed before this
  change, or it duplicates a confirmed finding. Give one line why.

A candidate that only a run could prove, and no line shows, is rejected. The
verifier adds no finding of its own.

## Models

Where the harness lets you choose a model per agent, run Finder A and the
verifier on the strongest model available and Finder B one tier lower:
different models miss different things. Claude Code example: Fable for A and
verify with Opus for B, or Opus with Sonnet. Without that choice every pass
runs on the session's model, and nothing is recorded under **Not checked**.

## Report lines

The review report's `Passes` line names the mode, and in dual mode the model
of each pass, then the number of rejected candidates:

```markdown
Passes: dual (A <model> · B <model> · verify <model>) · Dropped after verify: <n>
Passes: single — <reason> · Dropped after verify: <n>
```

Only confirmed findings appear under P1, P2, and P3. **Not checked** joins the
checks each finder could not run, with no duplicates.

## Prohibited

- Never let a finder or the verifier edit files, post, approve, or start agents.
- Never show one finder the other's prompt or result.
- Never report a rejected candidate under a severity level.
- Never present a single-mode review as dual.
