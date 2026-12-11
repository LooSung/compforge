---
name: workflow-delivery-plan
description: Consolidate screens, state homes, implementation order, tests, review, and release risks into one execution plan.
tags: [workflow, planning, delivery]
stability: stable
---

# Workflow — Delivery Plan

## When to use
After Discovery/Design, or when requirements have arrived but the scope and
contract are too unclear to implement directly.
Merge the existing design notes into **one execution plan**.

## Purpose
- Make clear what to build.
- Make clear what not to build.
- Agree on the order to implement and verify.
- Surface the risks to check before review, commit, merge, and release.

## Checklist
- [ ] Write a Problem 1-Pager: Background, Problem, Goal, Non-goals, Constraints
- [ ] Define screens/flows and success criteria
- [ ] If there is an external contract (API/route/URL), define inputs/outputs/errors
- [ ] Separate page composition, feature folders, hooks, and the query layer
- [ ] Break the implementation order into small steps
- [ ] Test strategy: unit (hooks/pure), component (DOM), connected check if server data changed
- [ ] Review Focus: inputs the contract implies that no test above names
- [ ] Review checklist: file size, one export, state homes, accessibility
- [ ] Draft commit/push/MR/release notes
- [ ] Rollback or revert strategy

## Review Focus

A contract implies inputs that none of its examples show: an empty or very long
value, a second click before the first answer, a failed or slow request, a
screen reached by keyboard only. List the ones the test strategy does not name.
Give each its expected result and the test that will hold it. An input whose
result nobody has decided goes to Open Questions instead. With none, write
`none — <why>`.

Build and Test write these tests. Review checks that each one exists.

## Output

Save to `docs/delivery-plan.md` or `docs/<feature>/delivery-plan.md`:

```markdown
# <Feature> — Delivery Plan

## Problem 1-Pager
- Background:
- Problem:
- Goal:
- Non-goals:
- Constraints:

## Scope
- In:
- Out:

## Contract
- Screens / routes:
- Queries / mutations:
- URL state:
- Errors / empty / loading:

## Responsibility Map
| Concern | Page | Feature | Hook | Query |
|---|---|---|---|---|
|  |  |  |  |  |

## Implementation Order
1. Types / contracts
2. Query layer and hooks (with tests)
3. Presentational components
4. Page composition
5. Accessibility and named UI states
6. Component (DOM) checks

## Test Plan
- Unit:
- Component:
- Connected (manual):

## Review Focus
- <input no test above names> → <expected result> — test: <level, name>

## Review / Merge / Release
- Review checklist:
- Commit summary:
- MR notes:
- Deploy risks:
- Rollback:

## Open Questions
-
```

## Prohibited
- **Do not write it like an implementation result report** — organize what is to be done.
- **Do not write an unconfirmed contract as if confirmed** — if unknown, leave it in Open Questions.
- **Do not force company/framework-specific rules** — follow only the rules in the project `AGENTS.md`.
- **Do not list long file paths** — responsibility boundaries and order matter more.

## Next step
After user approval -> `workflow-skeleton`, or a small `workflow-implement` directly.
