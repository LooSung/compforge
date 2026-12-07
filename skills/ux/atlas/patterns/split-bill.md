# Split Bill · 비용 나누기

- Slug: `split-bill` · Kind: component · Category: `checkout` (Orders and payment)
- Summary: Splitting a total among people so it always adds up, with what is left shown on edits.
- Summary (ko): 총액을 여러 명에게 합계가 맞게 나누고 수정 시 남은 금액 표시

Split bill divides a shared cost among several people. The first split adds up to the exact total, down to the last won; editing one share shows what is left or over right away, and the rest can be re-split among the others.

## When to use

- One person paid and several people share the cost, as with meals, trips or group purchases.
- The total does not divide evenly, so rounding leaves a difference.
- Shares need adjusting person by person.

## When not to use

- Everyone pays their own share separately.
- Costs must be split by who had which item rather than by amount (an itemised split is needed).
- One person pays the whole amount.

## Accessibility

- Give each person an amount input labelled with their name and use inputMode="numeric" for a number keypad.
- Write what is left or over in words and symbols ("! ₩3,333 over"), not red alone, and announce it with role="status".
- Mark edited shares as "Edited" so people know which amounts stay fixed when the rest is re-split.
- Disable the request button until the shares add up.

## Alternatives

- [Checkout Summary](checkout-summary.md) — Checking how an amount is made up before paying.
- [Number Stepper](number-stepper.md) — Raising or lowering a small number such as the head count.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/split-bill)
