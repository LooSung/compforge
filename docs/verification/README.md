# Harness verification

Harness verification is release evidence, separate from the methodology
experiments under [`../proof/`](../proof/).

Each release record includes:

- the candidate commit and date;
- harness CLI versions that were actually probed;
- positive activation and isolated negative-control results;
- skipped checks and their release impact.

Records, newest first:

- [`antigravity-2026-12-11.md`](antigravity-2026-12-11.md) — Antigravity
  (`agy` 1.5.28) with the candidate linked into a workspace: the probe that
  failed, the runs that passed, why they are inconclusive about skill loading,
  and the installed global link that was not probed.
- [`crucible-review-2026-12-11.md`](crucible-review-2026-12-11.md) — one
  Crucible run with the independent review and a plan with a Review Focus:
  what the reviewer was given, what it found, and what was not exercised.
- [`ui-pattern-report-line-2026-12-08.md`](ui-pattern-report-line-2026-12-08.md)
  — the `UI Pattern:` lines in the completion report: the v1.14.1 baseline
  that drops them, three wordings of the fix, and Claude Code and Codex runs
  with an unchanged-experience control.
- [`ui-pattern-atlas-2026-12-07.md`](ui-pattern-atlas-2026-12-07.md) — clean
  installs on Claude Code and Codex given a plain "알림 설정 UI를 만들어줘":
  which catalog files each read and what it decided.
- [`long-run-gates-2026-12-02.md`](long-run-gates-2026-12-02.md) — live runs
  behind the Branch step, the standing-order resume, and Craft routing to the
  shared-core playbook, plus the eval that shows the added branch question.
- [`marketplace-2026-11-19.md`](marketplace-2026-11-19.md) — Claude Code
  plugin marketplace install, update, and removal, plus live root and
  activation probes on the installed copies.
- [`evals-2026-11-16.md`](evals-2026-11-16.md) — `claude plugin eval` with and
  without the plugin, plus Haiku and Sonnet, for v1.7.0.
- [`harness-cursor-negative-v1.3.5.md`](harness-cursor-negative-v1.3.5.md) —
  Cursor negative control passed after uninstalling HOME-scoped pack links.
- [`harness-v1.3.4.md`](harness-v1.3.4.md) — live activation for the `refactor`
  and `consult` commands; Cursor's negative control recorded as skipped.
- [`harness-v1.0.0.md`](harness-v1.0.0.md) — the v1 baseline.
