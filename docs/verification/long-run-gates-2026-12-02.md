# Branch step, run check, long runs, and the shared-core playbook — 2026-12-02

- Candidate: branch `feature/long-run-verification`, released as v1.13.0.
- Machine: macOS, Claude Code 2.1.330. Every live run is headless
  (`claude -p`), model `sonnet`.
- Load path: the candidate was copied to a scratch directory and loaded with
  `--plugin-dir` under a renamed plugin (`compcand`), because under its real
  name a candidate loses to the installed `~/.claude/commands/compforge`.
- The gate text is shared with OOPforge. The controls against main's text, the
  Crucible run, and the opt-out run were made on OOPforge's copy only; see its
  record of the same date.

## Live runs

| Check | Candidate |
|---|---|
| Craft on `main`, small fix, edit tools allowed | Stopped before editing and asked: 1 of 1 |
| Resume under a standing order (read-only session) | Read `long-run.md` and proposed the whole bundle: 1 of 1 |
| Craft routing, "move hooks and formatters duplicated across three apps into one shared package, results unchanged" | Selected `playbooks/extract-to-shared-core.md`: 1 of 1 |

The Craft stop was made before the opt-out sentence joined the Branch step, and
the resume run before `long-run.md` gained "go on to the next bundle while the
context budget allows".

## Plugin evals

`claude plugin eval . --model sonnet --judge-model sonnet --ablation none --runs 3`,
case `craft-vague-request` ("make a todo app"):

| | Candidate | main |
|---|---|---|
| Asks which branch to work on | 3 of 3 runs | 0 of 3 runs |
| `defaults` grader | passes 2 of 3 runs | passes 2 of 3 runs |
| `contract` grader | fails 3 of 3 runs | fails 3 of 3 runs |

The Branch step adds one question to a request that used to state its defaults
and go on. With the default Haiku judge and two runs, `defaults` fell from 3 of
3 votes on main to 0 or 1 of 3 on the candidate. `craft-small-fix` showed no
difference. The `contract` failure is the same on main and was not introduced
here.

## Not exercised

- Crucible, the opt-out, and any control against main's text on this pack.
- Parallel sessions, background-run rules, and tracker updates in
  `long-run.md`.
- A Jira write with the new Hangul and re-read rules.
- The playbook past routing: no extraction was run with it.
- Codex CLI and Cursor Agent.

Repository checks, the clean-HOME install smoke, and the init smoke pass on the
release commit.
