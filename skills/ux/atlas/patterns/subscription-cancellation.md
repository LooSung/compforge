# Subscription Cancellation · 구독 해지

- Slug: `subscription-cancellation` · Kind: component · Category: `leave-return` (Leaving and returning)
- Summary: Cancellation that states the end date first and finishes on one screen.
- Summary (ko): 끝나는 날짜를 먼저 알리고 한 화면에서 끝내는 해지

Subscription cancellation first shows until when the service keeps working and what changes after that, and then finishes the cancellation on one screen. Giving a reason is optional, and pausing is offered only as a choice side by side with canceling.

## When to use

- Ending a recurring payment.
- There's time left in the period.
- A pause is offered alongside cancellation.

## When not to use

- You'd hide cancellation behind several screens (see the roach motel).
- You'd block it by making a reason mandatory.
- You'd fade the cancel button and stress only the pause.

## Accessibility

- The reasons are radio buttons, with the legend saying they're optional.
- The cancel and pause buttons sit side by side at the same size.
- The result is read with role="status".

## Alternatives

- [Roach Motel](roach-motel.md) — The dark pattern of making cancellation hard.
- [Forced Continuity](forced-continuity.md) — The dark pattern of charging quietly after a free trial.
- [Account Deletion](account-deletion.md) — Deleting the account too.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/subscription-cancellation)
