---
name: playbook-bug-fix
description: Execution playbook to reproduce a UI or state bug with a failing test and resolve it with the smallest change.
tags: [playbook, bug-fix, tdd]
stability: stable
---

# Playbook — Bug Fix

## When to use

Use this when fixing a wrong state home, a broken interaction, an accessibility
regression, a filter/query mismatch, or any UI regression.

Follow `skills/workflow/test.md` for test design and run records.
Follow `skills/workflow/craft.md` for the Component Contract format and `skills/workflow/gates.md` for final verification.

## Checklist

- [ ] Write the symptom in one sentence. → verify: symptom is observable, not a guessed cause
- [ ] Find the affected hook, component, and state home. → verify: owner + home named
- [ ] Write a failing test that reproduces the bug. → verify: test fails for the reported symptom
- [ ] Confirm the test actually fails before the fix. → verify: red run recorded
- [ ] Write down the root cause. → verify: cause points at a state home, effect, or transition (`component-discipline` #12)
- [ ] Fix with the smallest code change. → verify: diff limited to the failing path (surgical)
- [ ] If the fix fails, take it out before the next attempt. → verify: after the third failed fix, stop (**Three failed fixes**)
- [ ] Confirm the failing test and related regression tests pass. → verify: green run recorded
- [ ] Follow the verification and completion report in `skills/workflow/gates.md`. → verify: Scope drift is `none` (or justified)

## Three failed fixes

A fix has failed when the reproducing test is still red, another test turned
red, or a review, Crucible's included, shows a wrong result on other input that
the old code got right. After the third failed fix, stop. Do not try a fourth.

Three wrong causes point at the structure, not at one more line. Look at it
again: does the state live in the wrong home, do two owners write the same
state, does each fix move the failure somewhere else? Report the three attempts
and what each one showed, and ask whether to go on with a new cause or open a
separate Refactor or Design job.

## Prohibited

- Do not fix directly without a failing test.
- Do not add a `useEffect` that only masks the symptom.
- Do not mix a bug fix with structural rework.
- Do not try a fourth fix after three have failed.
- Do not claim done if you could not reproduce it.
- Do not change code to match a comment. A comment that contradicts passing
  tests is a stale comment to report, not the bug (`component-discipline` #13).
