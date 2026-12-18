---
name: hard-rules
description: Detector-readable Compforge Hard Rules as MUST / SHOULD / NEVER. Canonical list; do not keep a second prose copy.
tags: [rules, react, typescript, detector]
stability: stable
---

# Hard Rules (v1.0)

One list. Detector IDs in backticks. Limits come from review focus and agent
context size. Validated at todo scale against `examples/` and published proof
runs. Larger examples may re-baseline.

The ladder in `component-discipline.md` decides what not to write. This file
is the mechanical subset a detector can read.

## MUST

- A component file MUST be 200 lines or fewer. `FILE_OVER_200_LINES`
- A file MUST export at most one component. `MULTIPLE_EXPORTED_COMPONENTS`
- A skill file MUST be 200 lines or fewer and teach one concept.
- TypeScript MUST use `strict: true`.
- State updates MUST go through the state API (`setX`, store actions).
- Business logic MUST live in hooks or pure functions, not in JSX bodies.
- Server data MUST live in a query layer, never in `useState`. `SERVER_DATA_IN_USESTATE`
- Bookmarkable UI state MUST live in the URL.
- Features MUST be composed at the app/pages level.
- Logic hooks and pure domain functions MUST ship with tests.
- Pages/routes MUST compose features and MUST NOT contain business logic.
- Each feature MUST be its own folder once the app has more than one feature.
- An interactive control MUST have an accessible name — text, `aria-label`, or
  `aria-labelledby`. `CONTROL_WITHOUT_ACCESSIBLE_NAME`
- A form control MUST be labelled by a wrapping `<label>`, `htmlFor`, or
  `aria-label`. A placeholder is not a name. `FORM_CONTROL_WITHOUT_LABEL`
- A click target MUST be reachable by keyboard — use a real control, or supply
  role, `tabIndex`, and a key handler. `INTERACTIVE_HANDLER_WITHOUT_KEYBOARD`

## SHOULD

- Intent SHOULD live in names, types, and tests. A comment SHOULD carry only a
  why they cannot, anchored to an existing test or link. Doc comments and tool
  directives are exempt.
- Shared state SHOULD use composition (`children`) before context.
- `useEffect` SHOULD be a last resort: synchronize with an external system only.
- A structure SHOULD earn its exemption by naming the invariant it protects
  and the user's word for it. Ask about public names only; default internal ones.
- Ask for approval in the user's words, not Contract jargon.

## NEVER

- NEVER commit `any`. Use `unknown` and narrow. `ANY_TYPE`
- NEVER mutate state, props, or store objects in place.
- NEVER derive or transform data in `useEffect`. `DERIVED_STATE_IN_EFFECT`
- NEVER fetch server data with `useState` + `useEffect` chains.
- NEVER drill props more than two levels.
- NEVER import across sibling features. `react-vite-feature`: no barrels;
  import files directly. `react-vite-fsd`: cross-slice imports go through the
  public API only. Direction differs per stack — feature stacks
  `shared ← features ← app`; FSD
  `shared ← entities ← features ← widgets ← pages ← app`.
- NEVER narrate code in comments.
- NEVER change code only to match a comment. Act on a test or on history that
  shows which side changed last; otherwise change neither and report it.
- NEVER mix unrelated refactors into a feature or bug fix.
- NEVER ship a defect your change makes newly reachable; fix it minimally.

## Project rules come first

The target project's own rules — its `AGENTS.md` or `CLAUDE.md`, and its lint
configuration — outrank this list and every Compforge default.

- Where they differ, follow the project rule and do not propose changing it.
- A different tool for the same intent is not a conflict: the project's own
  request hook, test runner, or lint-enforced folder layout. Do not record it.
- A real conflict is recorded once per project, in one table: Compforge rule,
  project rule, which applies, why. Its home is `## Compforge rule conflicts`
  in the project's `AGENTS.md`; add the section only after the user agrees,
  and until then keep the table in the current design document and say so in
  the report.
- Read that table before writing a row. A listed conflict is settled: cite the
  row, and never copy the table into another document.
- Where the project has no rule, the Compforge rule applies.

## Blocking versus review

Import zones, FSD steiger, `any`, and `strict: true` are **blocking** where
`compforge init` installed them. Detector findings on this list are **non-blocking**
PR review unless that policy file says otherwise. See `skills/skeleton/lint-enforcement.md`.
