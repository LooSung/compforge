# Roach Motel · 해지 미로

- Slug: `roach-motel` · Kind: concept · Category: `dark-patterns` (Dark patterns)
- Summary: Easy to sign up, hard to cancel.
- Summary (ko): 가입은 쉽고 해지는 어렵게

A roach motel lets people sign up with one button but makes canceling go through phone calls, many steps, and hidden menus. The right way is to let people cancel where they signed up, with the same effort, and tell them how much time they have left.

## Origin

Named after the ad line for the Roach Motel bug trap: roaches check in, but they don't check out. It's one of the types Harry Brignull described when he coined the term dark pattern in 2010.

## When to use

- You review subscription cancellation or account deletion flows.
- You compare the number of steps to sign up and to cancel.
- You draw the line for retention screens.

## When not to use

- You'd accept cancellations only by phone or chat.
- You'd hide the cancel button behind several steps.
- You'd push offers again and again before letting people cancel.

## Accessibility

- Make the cancel button findable the same way as other buttons.
- Don't hide guidance in small, faint gray text.
- State the remaining service period in words.
- Report the cancellation result right away.

## Alternatives

- [Forced Continuity](forced-continuity.md) — Flows where a trial turns into a paid plan.
- [Subscription Cancellation](subscription-cancellation.md) — A fair cancellation flow that states the end date first and finishes on one screen.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/roach-motel)
