# Success Screen · 완료 화면

- Slug: `success-screen` · Kind: component · Category: `completion` (Completion and rewards)
- Summary: The result and next steps after payment or sign-up.
- Summary (ko): 결제·가입 뒤 결과와 다음 단계

A success screen announces the result with a clear heading right after payment or sign-up, along with the details people want to check at once, such as the order number and amount, and the next actions. Focus moves to the heading so screen reader users hear the result right away.

## When to use

- Right after finishing something hard to undo, such as a payment, order, sign-up, or booking.
- People want to recheck a number or amount.
- The next thing to do is set.

## When not to use

- Light results such as saving (use a toast).
- People keep working on the same screen (use an inline confirmation message).
- You'd bury the result under ads and recommendations.

## Accessibility

- When the screen opens, move focus to the heading so the result is read first.
- Information to check is a dl list pairing names and values.
- The check icon is decorative, so it's aria-hidden.
- Next action buttons are told apart as primary and secondary by their look.

## Alternatives

- [Confirmation Message](confirmation-message.md) — Reporting a result without changing screens.
- [Receipt Summary](receipt-summary.md) — Showing amount details closely.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/success-screen)
