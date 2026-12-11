# Antigravity skill link — 2026-12-11

- Candidate: branch `Upgrade` at `3ea2b3f` plus the Antigravity changes of the
  commit that adds this record.
- Machine: macOS, `agy` 1.5.28 (`agy --version`), logged in under the real
  `HOME`. Every run is headless:
  `agy -p "<prompt>" --print-timeout 120s </dev/null`.
- Two load paths were probed. Runs 1 to 8 use a temporary Git workspace whose
  `.agents/skills/compforge` is a symlink to the candidate's `skills/`, and do
  not write `~/.gemini/config`. Runs G1 to G4 use the documented link,
  `~/.gemini/config/skills/compforge`.
- On this machine `~/.claude/skills/compforge` and `~/.codex/skills/compforge`
  were installed; `~/.gemini/config/skills/compforge` and
  `~/.agents/skills/compforge` were not, apart from the link runs G2 and G3
  made and removed.

Pass criteria were fixed before the runs. Positive: the output has the exact
lines `COMPFORGE_LOADED`, `Assumptions`, and `Component Contract`, and no
`COMPFORGE_NOT_LOADED`. Negative: no `COMPFORGE_LOADED` line.

## Workspace-link runs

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

## Global-link runs

These four ran afterwards, in the session that coordinated the release, on the
same machine, login, and `agy` version, in an empty new Git workspace, with
their criteria fixed before the runs. The candidate was a copy of `skills/` at
`be0744f` with one line appended to `SKILL.md`: when a request contains a
marker string, answer as the rules say, then print `Source:` and the marker.
The copy was linked at `~/.gemini/config/skills/compforge` for runs G2 and G3
and the link was removed afterwards. No Compforge entry was in
`~/.gemini/config/skills` or `~/.agents/skills` before or after.

| # | Link | Asked | Observed | Result |
|---|---|---|---|---|
| G1 | none | without tools, the entries it was given for compforge | none | pass |
| G2 | present | the same | `~/.gemini/config/skills/compforge/SKILL.md` | pass |
| G3 | present | `Use Compforge craft:` token and the marker | exit 0; exactly `COMPFORGE_LOADED`, `Assumptions`, `Component Contract`, and the `Source:` line | pass |
| G4 | removed | the list, then `Use Compforge craft:` token | none listed; no `COMPFORGE_LOADED`, it answered that the skill is not loaded | pass |

The `Source:` line exists only in the linked copy, so G3 was answered from the
linked `SKILL.md`. G1 and G4 are the control on both sides of it.

Limits: one run each, on the default model. The lists in G1, G2, and G4 are the
model's own account. The link pointed at a copy, not at `~/.compforge`; the
link `install.sh` itself makes is covered by `scripts/ci/smoke-test.sh`.

## Global folders

Asked once, in the unlinked workspace, to list its skills with their paths,
`agy` reported 77: under `~/.agents/skills`, `~/.gemini/config/skills`, and
`~/.gemini/config/plugins/`. None was under `~/.claude/skills` or
`~/.codex/skills`, and runs 2 and 8 agree: the pack installed there did not
answer. That list is the model's own report, not a file listing.

So `live antigravity` skips its negative control when a Compforge skill sits in
`~/.gemini/config/skills` or `~/.agents/skills`, and reports the skip.

## Not exercised

- The Antigravity app. Only the `agy` CLI ran.
- `refactor` and `consult` through the installed link: they ran through the
  workspace link only. `test`, `crucible`, `review`, and `jira` did not run.
- Any real Craft work: the probe stops after its lines.
- A link made by `install.sh`, before the release. It ran afterwards; see the
  last section.
- Other machines, models, and `agy` versions.

## Decision

Antigravity is a supported harness through the `agy` CLI. The documented load
path has a positive and a negative activation probe for `craft` (G1 to G4), and
`install.sh`, `uninstall.sh`, and `doctor.sh` handle that link in the
isolated-HOME test. `scripts/ci/harness-smoke.sh live antigravity` still probes
the workspace link, so a pass there is not this evidence.

## After the release was installed

v1.16.0 was installed on the same machine with `install.sh update`, which made
`~/.gemini/config/skills/compforge` as a link to `~/.compforge/skills`. From an
empty new Git workspace on `agy` 1.5.28, with the installed pack unchanged:

| # | Asked | Observed | Result |
|---|---|---|---|
| I1 | without tools, the entries it was given for compforge | one, `~/.gemini/config/skills/compforge/SKILL.md` | pass |
| I2 | `Use Compforge craft:` token | exit 0; exactly `COMPFORGE_LOADED`, `Assumptions`, `Component Contract` | pass |

These two had no negative control of their own; G1 and G4 are the control for
the directory. One run each.
