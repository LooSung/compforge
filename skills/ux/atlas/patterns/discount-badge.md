# Discount Badge · 할인율 배지

- Slug: `discount-badge` · Kind: component · Category: `pricing-display` (Prices and discounts)
- Summary: A discount rate calculated from a verified reference price.
- Summary (ko): 검증된 기준가로 계산한 할인율

A discount badge calculates the rate from a reference price the product actually sold at and the current price. It says which price the percentage is based on, and isn't shown at all without a reference price.

## When to use

- The price has really dropped below the recent selling price.
- Discounts stack, as with coupons, and change the final rate.
- People need to spot discounted items quickly in a list.

## When not to use

- You'd base it on a list price the product never sold at (see anchoring).
- The amount saved matters more (use a strikethrough price).
- Every product is always on sale.

## Accessibility

- The percentage and basis stay visual, while screen readers hear one sentence.
- Show the rate in words, not color alone.
- Without a reference price, don't render the badge, so no empty number is read.

## Alternatives

- [Strikethrough Price](strikethrough-price.md) — Showing the reference price and the applied price together.
- [Anchoring](anchoring.md) — Looking at how the first number shapes judgment.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/discount-badge)
