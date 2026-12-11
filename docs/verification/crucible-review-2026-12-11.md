# Crucible's independent review and Review Focus — 2026-12-11

- Candidate: branch `Upgrade`, released as v1.15.0.
- Machine: macOS, Claude Code 2.1.341. The run is headless (`claude -p`), model
  `sonnet`, project settings only, no MCP servers, edits accepted, and a fixed
  list of shell commands allowed.
- Load path: the candidate was copied to a scratch directory and loaded with
  `--plugin-dir` under a renamed plugin (`compcand`), so the installed pack
  could not answer.
- Project: a copy of `examples/todo-react-feature` as its own Git repository on
  a `feature/` branch, with its dependencies installed.
- Request, in Korean: add a button that clears every completed todo, disabled
  when none is completed. Two turns: the request, then "approved, on this
  branch, to the end".

## The run

One run. Each line is what the transcript shows.

| Step | Observed |
|---|---|
| Plan | Read `workflow/delivery-plan.md`. The plan's Review Focus listed four inputs the request did not name (a completed todo hidden by the filter, the first todo completed, a second click before the answer, loading), each with its expected result and a named test. Stopped for approval with one question. |
| Build | One commit, with the four Review Focus tests in it. |
| Independent review | One agent started after the commit, of a type without edit tools. Its prompt held the path of `workflow/review.md`, the project, the plan path, and the commit range, and told it to change no files. It read the diff, the plan, the Hard Rules, and the pattern guides, called the harness bug reviewer, and changed nothing. |
| Findings | P1 0, P2 0, P3 3. Nothing was fixed. The three went under Remaining Risks, each with its `Next` line. |
| Refactor, Test | Refactor skipped with its reason. Test found no gaps and said why. |
| Report | The `Review:` line was present. No second review ran. |

The reviewer could not run the project's checks or the pack reviewer: the
commands needed an approval the headless run could not give. It said so under
**Not checked**, and said its result rested on reading the code.

Time and cost: 52 s up to the approval stop, then 129 s to the end; $0.72 for
the whole run. The review is inside the second time and was not timed alone.

## Not exercised

- A P1 or P2 finding of any kind: a behavior fix with a failing test, a
  finding no test reproduces, a `refactor` finding, and a finding without a
  `Next` line.
- `Compforge independent review: off`, and a harness that cannot start an
  agent.
- The stop after three failed fixes.
- Codex CLI and Cursor Agent.

OOPforge ran the same text on a backend project, with the switch off and with
a planted defect; its record is in that repository's `docs/verification/`.

Repository checks and the clean-HOME install smoke pass on the release commit.
