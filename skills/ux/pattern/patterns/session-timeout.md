# Session Timeout Warning · 자동 로그아웃 안내

- Slug: `session-timeout` · Kind: component · Category: `leave-return` (Leaving and returning)
- Summary: A warning that shows the time left and extends it in one step.
- Summary (ko): 남은 시간을 알리고 한 번에 연장하게 하는 경고

A session timeout warning shows the time left and an extend button before a sign-in ends from inactivity. After a sign-out, it says whether the work in progress was saved, and signing in again lets people pick up where they left off.

## When to use

- Services that must sign people out after inactivity, such as finance or government.
- A sign-in may end during long input.
- Screens used on shared devices.

## When not to use

- Services where staying signed in for a long time is fine.
- You'd sign people out suddenly without showing the time left.
- You'd discard work in progress on sign-out.

## Accessibility

- role="alertdialog" reads the title together with the time left.
- Following WCAG 2.2.1, offer a way to extend the time limit.
- After sign-out, move focus to the Sign in again button.

## Alternatives

- [Countdown](countdown.md) — Showing only the time left.
- [Alert Dialog](alert-dialog.md) — An ordinary warning window.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/session-timeout)
