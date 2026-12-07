# Pause Subscription · 구독 일시정지

- Slug: `pause-subscription` · Kind: component · Category: `leave-return` (Leaving and returning)
- Summary: Pauses for one to three months instead of cancelling, with the restart date shown up front.
- Summary (ko): 해지 대신 1~3개월 멈추고 다시 시작할 날짜를 미리 보여 줌

An option to pause a subscription for a set time instead of ending it. Each length shows the day billing starts again, and once paused the card keeps that date and a button to restart now.

## When to use

- The reason for leaving is temporary, such as being busy, travelling or money.
- Keeping saved lists or settings ready for when people come back.
- Showing it beside cancelling on the cancellation screen.

## When not to use

- Hiding the cancel button or making people pause before they can cancel.
- Restarting billing without notice when the pause ends.
- One-off purchases.

## Accessibility

- Group the lengths in a fieldset and legend so "How long would you like to pause?" is read with them.
- Put the restart date inside each option's name so it is heard before choosing.
- Include the chosen length in the confirm button's name, such as "Pause for 2 months".

## Alternatives

- [Subscription Cancellation](subscription-cancellation.md) — Ending the subscription for good.
- [Dormant Account Notice](dormant-account.md) — Tidying up an account left unused for a long time.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/pause-subscription)
