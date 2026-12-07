# Checkout Summary · 결제 금액 확인

- Slug: `checkout-summary` · Kind: component · Category: `checkout` (Orders and payment)
- Summary: The amounts that make up the total and the required consent, in one place.
- Summary (ko): 합계를 이루는 금액과 필수 동의를 한곳에

A checkout summary shows the item total, shipping, and discounts line by line right before payment, with the final amount large. Discounts show as subtracted amounts, the pay button repeats the final amount, and it turns on only after required consent.

## When to use

- At the bottom of the order form, before the pay button.
- Discounts and shipping are added.
- Payment consent is needed.

## When not to use

- Receipts after payment (use a receipt summary).
- You'd add costs for the first time at the last step (see hidden costs).
- Simple purchases with a single amount.

## Accessibility

- The amount list is a dl, read as pairs of names and values.
- The final amount is read via aria-live when it changes.
- The pay button is disabled until consent is given.

## Alternatives

- [Receipt Summary](receipt-summary.md) — Showing the details after payment is done.
- [Hidden Costs](hidden-costs.md) — The dark pattern of hiding costs until the end.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/checkout-summary)
