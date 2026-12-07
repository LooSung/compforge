# Forced Continuity · 몰래 자동 결제

- Slug: `forced-continuity` · Kind: concept · Category: `dark-patterns` (Dark patterns)
- Summary: Turning a trial into a paid plan while hiding the terms.
- Summary (ko): 전환 조건을 숨긴 채 체험을 유료 결제로 넘기기

Forced continuity hides the payment terms in small print when a free trial starts and switches to a paid plan without notice when it ends. The right way is to state the billing date and amount clearly, remind people before charging, and make canceling easy.

## Origin

Harry Brignull listed it as a dark pattern type in 2010 for free trials that silently roll over into paid subscriptions without warning or an easy way to cancel.

## When to use

- You design free trials or auto-renewing subscriptions.
- You decide when to send the pre-charge reminder.
- You review the wording on the trial start screen.

## When not to use

- You'd put the billing terms only in small gray text.
- You'd charge right away with no reminder.
- You'd make canceling hard.

## Accessibility

- Put the billing date and amount near the button, in text of the same size.
- Don't hide the terms in faint small print.
- Show the reminder setting's state in words.
- Explain how to cancel on the same screen.

## Alternatives

- [Roach Motel](roach-motel.md) — Making cancellation hard.
- [Hidden Costs](hidden-costs.md) — Charges revealed later.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/forced-continuity)
