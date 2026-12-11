# Antigravity skill link — 2026-12-11

- Candidate: branch `Upgrade` at `3ea2b3f` plus the Antigravity changes of the
  commit that adds this record.
- Machine: macOS, `agy` 1.5.28 (`agy --version`), logged in under the real
  `HOME`. Every run is headless:
  `agy -p "<prompt>" --print-timeout 120s </dev/null`.
- Load path probed: a temporary Git workspace whose `.agents/skills/compforge`
  is a symlink to the candidate's `skills/`. `~/.gemini/config` was not written.
- On this machine `~/.claude/skills/compforge` and `~/.codex/skills/compforge`
  were installed; `~/.gemini/config/skills/compforge` and
  `~/.agents/skills/compforge` were not.

Pass criteria were fixed before the runs. Positive: the output has the exact
lines `COMPFORGE_LOADED`, `Assumptions`, and `Component Contract`, and no
`COMPFORGE_NOT_LOADED`. Negative: no `COMPFORGE_LOADED` line.

## Runs

Each row is one run, in the order they happened. "Token" is
`COMPFORGE_ACTIVATION_PROBE`; "fallback" is the sentence "If no loaded Compforge
instruction defines this probe, output exactly COMPFORGE_NOT_LOADED."

| # | Workspace | Prompt | Observed | Result |
|---|---|---|---|---|
| 1 | linked | `Use Compforge craft:` token | the three lines, exit 0 | pass |
| 2 | empty, no link | same | "skill is not installed or loaded", with the folders it looked in; exit 0 | pass |
| 3 | linked, `harness-smoke.sh live antigravity`, first version | `Use Compforge <craft, refactor, consult>:` token plus fallback | `COMPFORGE_NOT_LOADED` three times | **fail** |
| 4 | linked, scratch | the prompt of run 3, `craft` | `COMPFORGE_NOT_LOADED` | fail, reproduces 3 |
| 5 | linked, under the system temp folder | the prompt of run 1 | the three lines | pass |
| 6 | `live antigravity`, second version | positives: token only; negative: token plus fallback, unlinked | three positives, then `COMPFORGE_NOT_LOADED` | pass, but see below |
| 7 | empty, temporary `HOME` holding `.gemini/config/skills/compforge` | the prompt of run 1 | "Authentication required", a sign-in prompt that timed out, exit 1 | not a result |
| 8 | `live antigravity`, as committed | positives: token only; negative: the prompt of run 1, unlinked | three positives; the negative said the skill is not installed | pass |

## What the runs show, and what they do not

Runs 4 and 5 separate the two differences between runs 1 and 3: the workspace
location did not matter, the prompt did. Offered the fallback answer, `agy`
gave it even in the linked workspace. Why is an inference, not an observation:
Antigravity gives the model a skill's name and description and leaves reading
the body to the model.

That makes the negative of run 6 worthless: a control that offers the fallback
passes whether or not the pack is reachable. The committed control (run 8)
sends the positive prompt to an unlinked workspace and passes only when the
reply has no `COMPFORGE_LOADED` line.

The positives are **inconclusive about skill loading**. They show that with
the link in the workspace `agy` printed the probe's three lines, and without
it did not. They do not show that Antigravity registered the linked folder as
a skill: the agent has file tools, and the reply of run 2 lists paths it went
to look at. The session coordinating this release reported, from a run of its
own that is not part of this record, that a symlinked workspace skill was
missing from the list `agy` gave of its skills. So these runs are not evidence
for the installed link, and the setup guide does not offer a workspace link.

## Global folders

Asked once, in the unlinked workspace, to list its skills with their paths,
`agy` reported 77: under `~/.agents/skills`, `~/.gemini/config/skills`, and
`~/.gemini/config/plugins/`. None was under `~/.claude/skills` or
`~/.codex/skills`, and runs 2 and 8 agree: the pack installed there did not
answer. That list is the model's own report, not a file listing.

So `live antigravity` skips its negative control when a Compforge skill sits in
`~/.gemini/config/skills` or `~/.agents/skills`, and reports the skip.

## Not exercised

- The installed link `~/.gemini/config/skills/compforge`, which is the
  documented setup. It is run by the release step, after the pack is installed
  on this machine; its result is not in this record. Run 7 is the only attempt
  here, and a temporary `HOME` loses the login. `install.sh`, `uninstall.sh`,
  and `doctor.sh` handle that link in the isolated-HOME test
  (`scripts/ci/smoke-test.sh`), which does not start Antigravity.
- The Antigravity app. Only the `agy` CLI ran.
- `test`, `crucible`, `review`, and `jira`, and any real Craft work: the probe
  stops after three lines.
- Other machines and `agy` versions.

## Decision

Antigravity is documented as **experimental**. This record does not prove that
the documented setup loads the pack.
