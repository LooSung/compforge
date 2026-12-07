# Success Checkmark · 체크 애니메이션

- Slug: `success-checkmark` · Kind: component · Category: `completion` (Completion and rewards)
- Summary: A checkmark that draws itself.
- Summary (ko): 그려지는 체크 표시

A success checkmark fills a circle and then draws a check in one stroke. Use it briefly for a success people waited for, such as a money transfer, and state the result in words too.

## When to use

- Success after a short wait, as with a transfer or payment.
- The first thing seen on a result screen.
- Once per screen.

## When not to use

- It would repeat for every item in a list.
- You'd hide the chance of failure and make it look like success.
- Long, flashy staging.

## Accessibility

- The check mark has role=img and a name (Sent).
- The result message is also announced with role=status.
- With reduced motion, the finished mark shows at once without drawing.
- The button stays disabled while sending so nothing is sent twice.

## Alternatives

- [Success Screen](success-screen.md) — Showing the result and next steps together.
- [Confetti](confetti.md) — Big achievements such as reaching a goal.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/success-checkmark)
