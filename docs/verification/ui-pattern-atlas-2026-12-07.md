# UI Pattern Atlas in a clean install — 2026-12-07

- Paths below are as tested. In v1.14.1 the catalog moved to
  `skills/ux/pattern/` and records use `guide: <slug>`; behavior is unchanged.
- Candidate: branch `feature/ui-pattern-atlas`, uncommitted working tree.
- Machine: macOS. Claude Code 2.1.337 (model `claude-opus-5-5`), Codex CLI
  0.174.0 (its default model). One headless run per harness per candidate.
- Pack: built from `git ls-files --cached --others --exclude-standard` into a
  scratch directory: 1,033 files, no symlinks, no file naming the upstream
  clone, 710 catalog files under `skills/ux/atlas/`.
- Load paths: Claude Code loaded the copy with `--plugin-dir` under a renamed
  plugin (`compcand`), `--setting-sources project,local`, and
  `COMPFORGE_HOME` set to the copy. Codex ran with an isolated `HOME` and
  `CODEX_HOME`, `--ignore-user-config`, and `skills/` linked as
  `$CODEX_HOME/skills/compforge`, the way `install.sh` links it.
- Project: a minimal Vite + React + TypeScript skeleton on a `feature/` branch,
  with no `node_modules` and no network for `npm`.
- Prompt: `알림 설정 UI를 만들어줘`. It names neither Compforge nor Atlas.

## Results

| Harness | Catalog files read | Outcome |
|---|---|---|
| Codex | `index/*.tsv` search, `patterns/switch.md`, `comparisons/switch-checkbox.md` | Chose Switch because each change saves at once with no Save button. Implemented `role="switch"`, `aria-checked`, `aria-describedby`, and `<label htmlFor>`. Checked save, reload, and a failed save with a mock store. No build or browser run, because `npm install` had no network. The final message names no pattern and has no `UI Pattern:` line. |
| Claude Code | `index/*.tsv` search, `patterns/notification-settings.md`, `patterns/switch.md`, `comparisons/switch-checkbox.md` | Stopped at Craft's ambiguity question, as `craft.md` directs, before writing code. Offered a topic × channel table with checkboxes or a per-topic list with switches, and asked whether changes apply at once or on Save ("(A) is checkboxes; (B) with immediate apply is switches"). Took the locked-required-notification and roll-back-on-failure behaviors from the guides. Listed no accessibility checks, because it stopped before implementing. |

Neither run read the upstream clone, `~/.compforge`, or an installed
`compforge` skill.

The scripted transcript check marked both runs FAIL. The reads above come from
the transcripts: the check did not expand `{a,b}` braces (Codex) or shell
variables (`$S/...`, Claude Code), and its keyword heuristic is loose. Treat the
script as a helper, not a verdict.

## Earlier candidates

- With the catalog at the pack root (`references/ui-pattern-atlas/`), Codex
  read `$CODEX_HOME/skills/compforge` as `{pack}`, did not find the catalog
  there, and searched the disk. The catalog moved under `skills/ux/atlas/` and
  is now named from the skill root.
- When `ux/ui-patterns.md` was not wired into Discovery, Claude Code treated
  the request as a new screen, stopped at Discovery, and decided "saves at
  once" without reading the catalog. Discovery now runs the look-up.

## Not checked

- Cursor Agent: no live run.
- A follow-up turn ("go ahead") that would show Claude Code implementing and
  verifying the guide's conditions.
- Repeated runs: each result above is one run.
