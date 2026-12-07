# Dormant Account Notice · 휴면 계정 안내

- Slug: `dormant-account` · Kind: component · Category: `leave-return` (Leaving and returning)
- Summary: A notice saying which account went dormant, when, and what was kept.
- Summary (ko): 어느 계정이 언제 휴면됐고 무엇이 남았는지 알리는 안내

A dormant account notice appears when people sign in to an account that went dormant after long disuse. It says which account, when it went dormant, and which points and order history were kept aside, and reactivates it in one step.

## When to use

- Services that store information of long-unused accounts separately.
- People sign in to a dormant account.
- Remaining points or history must be reported.

## When not to use

- Services that leave accounts as they are, with no dormancy.
- You'd string out long identity checks.
- You wouldn't say what was kept.

## Accessibility

- The stored information is read as a list.
- The check marks are decorative, so they're aria-hidden.
- The result is read with role="status".

## Alternatives

- [Resume Prompt](resume-prompt.md) — Welcoming people back without dormancy.
- [Login Form](login-form.md) — The sign-in step before.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/dormant-account)
