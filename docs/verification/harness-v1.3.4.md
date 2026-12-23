# v1.3.4 harness verification

## Candidate

- Tag: `v1.3.4`
- Probed checkout: `v1.3.3` (`47a972f`) plus the changes in this release
- Date: 2026-08-26
- Policy: local authenticated checks; no repository provider secrets

This record exists because v1.3.0 added the `refactor` and `consult` commands
after the v1.0.0 baseline. Those command paths had static packaging evidence but
no live activation record.

## Activation and isolation

| Harness | CLI version | Positive | Negative | Status |
|---|---|---|---|---|
| Claude Code | 2.1.212 | `craft`, `refactor`, `consult` via session `--plugin-dir`, plus the candidate plugin root | `--safe-mode` isolated | pass |
| Codex CLI | 0.148.0 | `craft`, `refactor`, `consult` under an isolated `CODEX_HOME` with `--ignore-user-config` | isolated `CODEX_HOME` | pass |

Positives require `COMPFORGE_LOADED`, Assumptions, and Component Contract.
Negative controls require `COMPFORGE_NOT_LOADED` and the absence of
`COMPFORGE_LOADED`.

## Release decision

The `refactor` and `consult` command paths are proven live on Claude Code and
Codex CLI, and both negative controls hold.
