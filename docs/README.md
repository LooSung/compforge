# Compforge documentation

Use this index to find the smallest document for the job.

Active documents describe current behavior. Release archives, published proof
results, verification records, and research notes preserve historical facts;
do not rewrite them to match the current pack.

## Setup

- [Install, update, remove](setup/install.md)
- [Claude Code](setup/claude-code.md)
- [Codex CLI](setup/codex.md)
- [Cursor Agent CLI](setup/cursor.md)

## Project and compatibility

- [Positioning and evidence standard](project/positioning.md)
- [1.x direction and non-goals](project/direction.md)
- [Support scope and compatibility](reference/support-scope.md)
- [Current changelog](../CHANGELOG.md)

## Reference

- [Reviewer checklist](reference/reviewer-checklist.md)
- [Skill stability](reference/skill-stability.md)
- [Pack path convention](reference/path-convention.md)
- [Korean methodology guide](reference/methodology.ko.md) — concepts, not a skill mirror

## Guides

- [Cart walkthrough](guides/cart/README.md) ·
  [한국어 개요](guides/cart/README.ko.md)
- [Harness guardrails for long or parallel runs](guides/harness-guardrails.md)

## Evidence

- [Methodology proof](proof/README.md)
- [Harness verification](verification/README.md)

Proof compares outcomes with and without Compforge. Harness verification proves
that documented agent load paths worked for a release. They are not the same
claim.

## Archives and governance

- [Release archive](releases/)
- [Contributing](../.github/CONTRIBUTING.md)
- [Security policy](../.github/SECURITY.md)

Agent-facing canonical instructions remain under [`../skills/`](../skills/).
The skill entry point is [`../skills/SKILL.md`](../skills/SKILL.md); notes for
agents changing Compforge itself are in [`../AGENTS.md`](../AGENTS.md).
