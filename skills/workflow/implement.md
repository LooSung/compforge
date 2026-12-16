---
name: workflow-implement
description: Implement one feature at a time into the approved skeleton, with tests. Logic in hooks, rendering in components.
tags: [workflow, react]
stability: stable
---

# Workflow — Implement

## When to use
After Skeleton is approved. One feature (or one screen slice) at a time.

## Checklist
- [ ] Re-read the Design's state placement table for this feature
- [ ] Implement hooks first, with tests (`skills/react/hooks-discipline.md`). Mock at the network boundary when needed.
- [ ] Wire server data through the query layer only (`skills/react/state-placement.md`). Add new internal API client calls as the query or mutation needs them.
- [ ] Implement components second, against the working hooks. Check the result in the DOM (`skills/workflow/test.md`). Keep unused candidates for hook fields, intent methods, and client calls while a later feature in the Design may use them; drop the rest in the last implement cycle.
- [ ] Cover the named UI states: loading / empty / error
- [ ] Implement and test the conditions listed under the Design's UI Patterns (`skills/ux/ui-patterns.md`)
- [ ] Type-check, lint, and tests pass locally

## Rules

- **One feature per implement cycle.** Finishing two features in one pass skips a checkpoint.
- Logic that grows past ~15 lines inside a component moves to a hook or pure function.
- No new state homes are invented here — a state not in the Design table goes back to Design (or gets a one-line amendment approved by the user).
- Match the file layout the Skeleton created; do not restructure while implementing.

## Verification

- Run the test suite and record commands + results.
- Verify the Hard Rules in `skills/principles/hard-rules.md` against changed files (file length, one export, no `any`, effects discipline).
- Spot-check `skills/antipatterns/` symptoms on the diff.
- For each UI pattern the Design lists for this feature, end the report with its two `UI Pattern:` lines (`skills/ux/ui-patterns.md` **Implement and verify**).

## Next step
After user approval -> next feature, or `workflow-test` for cross-feature verification
