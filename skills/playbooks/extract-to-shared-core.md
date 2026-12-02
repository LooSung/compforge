---
name: playbook-extract-to-shared-core
description: Execution playbook to move frontend logic duplicated across apps (hooks, API clients, pure functions) into one shared package, one app at a time, without changing results, and to prove it.
tags: [playbook, refactor, migration]
stability: experimental
---

# Playbook — Extract to a shared core

Contents: When to use · Order · Checklist · When apps diverged · Prohibited

## When to use

Several apps carry copies of the same frontend logic — hooks, API or socket
clients, pure functions — and the goal is one shared package. Everything the
user sees and every request sent stays the same. A behavior change, even a fix,
is a separate, approved job. Inside one repository, use
`skills/workflow/refactor.md`.

The shared core holds logic. Components, styling, and routing stay in each app.

Follow `skills/workflow/test.md` for test design and run records, and
`skills/workflow/gates.md` for final verification. A plan that covers several
apps runs under `skills/workflow/long-run.md` when the user gave a standing
order.

## Order

One app first: the one with the best local tooling. Finish it end to end, then
start the next. Never start all apps at once; every core API change would
ripple through every branch.

## Checklist

- [ ] Pin the original with an oracle: take the original modules at a pinned commit (`git archive <sha> -- <files>`), run them unmodified, generate inputs, and record outputs (return values, requests sent, thrown error name and message) with provenance (repo@sha, files, generator, runtime). → verify: three regenerations are byte-identical
- [ ] Fix the app's current results before touching it: characterization tests at the app's entry points, committed alone. Hooks and components run against fake sockets or a fake server and fake timers; requests are pinned by method, URL, and body; logs by level, text, and arguments. Real-timer and real-browser tests sit behind a flag, out of the default suite. → verify: the commit holds tests only; three green runs on the old code
- [ ] Extract as is: change only import paths and injection points. → verify: a diff against the original shows only those lines
- [ ] Keep the old code as `legacy` and put a same-name entry point in its place that delegates to the implementation a build-time setting picks (default: legacy). Normalize the setting to a literal so the unused side is tree-shaken. → verify: the legacy copy diffs clean; one implementation per setting value; an unknown value falls back to legacy; the legacy production build output has no core code
- [ ] Compare both modes on the full suite in every setting combination (all legacy, all core, each one alone). Put the mode in the test names. → verify: equal test counts per combination; names show the mode
- [ ] Prove the tests discriminate: a script mutates one spot in the core or the adapter, runs the pinned tests in core mode, and restores it. Core mutations must leave legacy mode green. → verify: a table of mutation → failing tests; each miss is explained and covered elsewhere
- [ ] When the core is known to change a result (an intended fix), run both sides together (shadow) and classify every difference with a reason code. → verify: unexplained differences = 0, pinned by a test
- [ ] Run it locally end to end: the real app in a browser, a fake backend, a recorder on the requests, both modes. → verify: what matched and what needs the real environment are both written down
- [ ] Compare the installed dependency set before and after. → verify: only the core package was added
- [ ] Write the report for this app and area: done, verified, mutation table, local run, decisions with evidence, not done. → verify: every "verified" line names a command and its result

## When apps diverged

Compare copies by content (hunks), not by file name. For each judgment that
differs:

- Add a behavior-named core option, default = the first app's behavior, when
  the difference is a few decisions inside shared code. Re-run the first app's
  pinned tests to prove the default did not move.
- Keep the layer in the app, with the reason recorded, when only one app has
  the feature or the difference is large.

Making the apps behave the same changes a result: list it, get approval, ship
it alone. A bug fixed in one copy but not another is recorded as a candidate,
never ported silently.

## Prohibited

- Do not change a result inside an extraction commit.
- Do not delete the legacy copy in the same change that adds the switch.
- Do not trust a green run without the test count and the mode in the names.
- Do not take expected values from the code being introduced.
- Do not move components or state placement in the same change; that is a
  separate refactor.
