---
name: ux-ui-patterns
description: Choose the interaction pattern for a frontend change from the bundled UI pattern catalog, record why in the existing artifact, and carry the guide's behavior and accessibility conditions into implementation, verification, and review.
tags: [ux, accessibility, patterns, react]
stability: experimental
---

# UI Patterns

Contents: When it applies · Catalog · Look up · Record · Implement and verify · Review · Prohibited

The pattern comes from what the person does; the component comes from the
project. The catalog picks the pattern and its conditions. The target project's
design system and existing components supply the code.

## When it applies

Apply this whenever a change alters what a person sees or does: a new screen,
a control, a message, an empty/error/loading state, a navigation path, or copy
that changes an action. Small changes count. The user does not need to mention
the catalog or patterns.

Skip it when the experience stays the same: hook internals, behavior-preserving
refactors, tests, types, tooling, and docs. Record nothing when skipped.

## Catalog

The catalog is bundled next to this file and works offline: `ux/pattern/`,
resolved from the same skill root as `workflow/craft.md`. Its `README.md` and
`LICENSE` hold the source (UI Pattern Atlas, MIT) and the pinned commit.

| Path | Holds |
|---|---|
| `index/<category>.tsv` | one row per pattern: slug, kind, English and Korean names, summaries, aliases, comparisons |
| `index/comparisons.tsv` | one row per comparison guide and its deciding question |
| `patterns/<slug>.md` | one guide: when to use, when not to use, alternatives, accessibility |
| `comparisons/<slug>.md` | two look-alike patterns: what is shared, what differs, how to decide |

Never fetch the upstream site or read an upstream clone; the bundle is the
source. Demo and component sources are not bundled.

## Look up

Read narrowly: search the index, then read only the guides you will use.

1. Name the user behavior in one phrase: what the person does, when it takes
   effect, how often, what is at risk. Example: "turns each notification type
   on or off; it applies at once".
2. Search the index with 2–4 terms in English and in the user's language,
   synonyms included. Never read the whole index or catalog.

   ```bash
   grep -i -E 'notif|알림|setting|설정' <skill root>/ux/pattern/index/*.tsv
   ```

3. Read 1–3 candidate `patterns/<slug>.md` files whole. Follow an Alternatives
   or Compare link only when it names a real competitor for this screen.
4. When two candidates both fit, or one guide's "When not to use" names the
   other, read `comparisons/<slug>.md` and answer its **Decide** question from
   the user behavior (for example `switch-checkbox`: applies at once → Switch;
   applies on Save → Checkbox).
5. Find the project's existing component for the chosen pattern (design
   system, `shared/ui`, component library) and use it. When it misses a
   condition the guide requires, name the gap instead of adding a parallel
   component.

## Record

Write the **choice line** before the first edit, in the artifact the workflow
already produces — the Craft Component Contract, the Design document, a
Consult answer or planning document. Never a separate report.

```markdown
UI Pattern: Switch (guide: switch; compared: switch-checkbox) — each notification applies the moment it is toggled; there is no Save button
```

The line is a record, not prose. Keep `UI Pattern:`, `guide:`, and `compared:`
as written, in English, whatever language surrounds it; the name and the reason
may be in the user's language. Leave out `compared:` when no comparison guide
was read.

When nothing fits, record the candidates and why:

```markdown
UI Pattern: none — reviewed segmented-control, tabs: neither fits a free-form weekly schedule grid
```

## Implement and verify

1. From the chosen guide, take only the behaviors and accessibility conditions
   that matter on this screen — usually 2–5. These become acceptance checks and
   Test Targets. A Switch, for example: `role="switch"` with `aria-checked`, the
   label toggles it, Space toggles it, the state shows by position as well as
   color, and a failed save rolls back with a message.
2. Implement them with the project's components.
3. Check each one with a test or a recorded manual step.
4. End the completion report — the last message of the run, however brief —
   with the choice line, copied, and a **result line**:

   ```markdown
   UI Pattern: Switch (guide: switch; compared: switch-checkbox) — each notification applies the moment it is toggled; there is no Save button
   UI Pattern: Switch — verified: role=switch + aria-checked (NotificationToggle.test.tsx), Space toggles (same test); not run: label click — no browser in this session
   ```

   Claim only checks that ran; list the rest after `not run:` with the reason.
   `verified:` and `not run:` stay as written too. A `UI Pattern: none` choice
   is reported with its one line.

## Review

For a diff that changes what a person sees or does, read the guide of each
pattern the changed code implements. Report a finding only when a changed line
breaks a guide condition: a missing accessibility condition, or a use the guide
lists under "When not to use" for this behavior. Cite the line and the guide
(`guide: <slug>`). Guide items the diff does not touch are not findings, and
preferring another pattern is not a finding by itself.

## Prohibited

- Reading the whole catalog, or citing a slug whose guide you did not read.
- Inventing guide content, or presenting inference as a guide statement.
- Copying guide text into the target project.
- Replacing an existing project component, or adding a dependency, only to
  match the catalog.
