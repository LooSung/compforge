---
name: workflow-gates
description: Shared startup, plan input, verification, and completion report for Craft, Refactor, Test, and Crucible.
tags: [workflow, react]
stability: stable
---

# Workflow — Gates

Craft, Refactor, Test, and Crucible open and close with these gates. Each
workflow adds only its own steps; none repeats them.

## Startup

1. **Resume** (`continuity.md`): list `.craft/`. If previous work exists, read
   `next-session-prompt.md` first and **emit the Resume block before any other
   output** — even if the user did not mention it. Re-scope an inherited prompt
   to one decision (under a standing order, read `long-run.md`: its bundle is
   the scope); it is evidence, not a session scope. If none exists and this
   is an execution task (feature, refactor, bug fix), create
   `.craft/<kind>-<slug>.md` and announce it in one line. Skip this for advisory
   or tiny tasks, or when `AGENTS.md` contains `Compforge continuity: off`.
2. Confirm the **work target**. For app work it is the frontend repo, not the
   Compforge **pack** (`~/.compforge`, skill paths). If `pwd` is the pack root
   during app work, confirm the agent was started from the target project. When
   maintaining Compforge itself, the pack root is the target.
3. **Branch**: on `main`, `develop`, or the default branch, **stop before the
   first edit and ask** whether to work there. With no work branch, ask whether
   you create one (`feature/…`, `refactor/…`, `bugfix/…`) or the user does. A
   delegated run does not ask; it uses the branch its prompt names. Skip when
   `AGENTS.md` contains `Compforge branch check: off`.
4. Resolve a path the user gives (`@…`, absolute, or relative) against the work
   target, never under `{pack}/docs/…` or `~/.compforge/…`. If it is missing,
   confirm the absolute path or project root with the user.
5. **Read narrowly**: in target code and logs, search first, read only the
   needed range, and print only summaries and failures. Read plans, work docs,
   rules, and skill files whole.
6. If you skip any step, leave a one-line reason.

## Plan input

When the user names an approved plan — a Delivery Plan, Design, or planning
document from Consult — or the work doc links one, read it before the code:

- Decisions it records are settled. Do not ask them again.
- Assumptions list only what the plan left open. A Contract cites the plan's
  sections instead of restating them.
- A conflict between the plan and the code is a stop: report it and ask.

A draft or unapproved plan is evidence, not a decision.

## Change reach

Craft and Refactor, before changing the name, shape, or meaning of something
already in use (hook, prop, shared type, field, route, query key, event).
Skip it for new or private code.

- Search what a compiler does not flag: mock and import paths in
  strings, query and storage keys, API and IPC fields, config.
- Name who uses it outside this repository: the API, a desktop shell,
  sibling apps.
  Read them if you can; never edit them unasked.

Completion report, on either path, one line per group:
`Reach: <consumer> — changed | unaffected | not checked (<why>)`. Write
`unaffected` only for code you read.

## Verification

- Complete the chosen workflow's checklist (each step should have a `verify:`).
- Check the project's stated rules (`AGENTS.md`,
  `skills/principles/hard-rules.md`) against the changed files and name them.
- Confirm **Scope drift** is `none`, or list every out-of-request change with a
  reason.
- Run the tests the change needs. Record reproducible commands, toolchain
  identity (node/npm path or version, required env vars), and results. Do not
  re-run a check already recorded in this run unless code changed since.
- A run counts only if it ran: test count above zero, expected names present,
  no old result file read. Force a rerun when the change lies outside the
  build's inputs (environment variables, runtime flags).
- Report an unobserved cause as an assumption, not a fact
  (`component-discipline` #12).
- **Live run** (`test.md`) is opt-in: launch the app only when the user asked or
  `Compforge live run: on` is set. Otherwise report `Live run: not run` and what
  to check by hand.
- **UI Pattern**: when the change alters what a person sees or does, check
  each guide condition you took (`skills/ux/ui-patterns.md`); the report's
  two `UI Pattern:` lines state what ran.
- For any failed or skipped check, give the reason and the risk.

## Completion report

Small path (Craft's **Size gate**) — three lines:

```markdown
Changed: <file — what changed>
Verified: <command and result | not run — why>
Scope drift: none | <change — why>
```

Standard path:

```markdown
## Design Decisions
-

## Verification
- Tests:
- Project rules:
- Scope drift: none | <file/change — why>

## Remaining Risks
-
```

**UI Pattern lines**: when the change alters what a person sees or does, end
the report with these two lines — on either path, however brief the final
message. A message that stops to ask is not a report. Copy the first from
where you recorded the choice. Keep the label and the `guide:`, `compared:`,
`verified:`, `not run:` keys in English as written, in any report language;
never fold them into prose. Without them the work is not reported.

```markdown
UI Pattern: <name> (guide: <slug>; compared: <slug>) — <deciding user behavior>
UI Pattern: <name> — verified: <conditions checked>; not run: <condition> — <why not>
```

No guide fits: one line, `UI Pattern: none — reviewed <slugs>: <why>`. The
experience is unchanged (hook internals, refactor, tests, tooling): no
`UI Pattern:` line anywhere.

Add `## Environment Facts` only when this session learned one: something the
next session would otherwise relearn the hard way, such as a hook that breaks
the dev server or a check slow enough to run once at the end. Offer to add it to
the target project's `AGENTS.md`, and add it only after the user agrees. Never
keep it only in agent memory or in `.craft/`.

**Completion gate**: if a continuity work doc exists, update it
(Status/Progress/Decisions) before reporting done. If the unit is done but work
remains, write `.craft/next-session-prompt.md` before reporting done — do not
wait to be asked (`continuity` Session cut).
