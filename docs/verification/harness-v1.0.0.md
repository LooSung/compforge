# v1.0.0 harness verification

## Candidate

- Tag: `v1.0.0`
- Commit: `3e38db9`
- Date: 2026-08-24
- Policy: local authenticated checks; no repository provider secrets

## Activation and isolation

| Harness | CLI version | Positive | Negative | Status |
|---|---|---|---|---|
| Claude Code | 2.1.212 | symlink install (`scripts/ci/smoke-test.sh`) | isolated HOME uninstall | pass (install lifecycle) |
| Codex CLI | 0.148.0 | symlink install (`scripts/ci/smoke-test.sh`) | isolated HOME uninstall | pass (install lifecycle) |

Claude and Codex **live** Craft activation (`./scripts/ci/harness-smoke.sh live
claude|codex`) is a maintainer check. v1.0.0 CI proves the install links, not a
headless Craft reply. Re-run those live probes before claiming a new CLI
version.

## Release decision

The Claude/Codex symlink install was proven on the candidate. Directory auto-discovery is not claimed.
Marketplace publication is out of scope.
