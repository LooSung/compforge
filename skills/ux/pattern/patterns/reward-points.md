# Reward Points · 적립금 표시

- Slug: `reward-points` · Kind: component · Category: `pricing-display` (Prices and discounts)
- Summary: Points to be earned and when they're paid.
- Summary (ko): 적립 예정 금액과 지급 조건

Reward points show the points to be earned, calculated from the amount and the earning rate. Choices that change the rate, such as the payment method, update the amount at once, and it states when points are paid and where they can't be used.

## When to use

- The earning rate differs by payment method or tier.
- You tell people their benefit before ordering.
- There are payout timing and usage conditions.

## When not to use

- You'd present points not yet confirmed as if they were.
- The earning conditions are too complex for one line.
- Screens unrelated to payment.

## Accessibility

- The expected points are read via aria-live whenever they change.
- The payout conditions sit in text right below the amount.
- Show both the percentage and the amount so the calculation is clear.

## Alternatives

- [Discount Badge](discount-badge.md) — A benefit taken off right now.
- [Free Shipping Progress](free-shipping-progress.md) — A benefit for reaching an amount threshold.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/reward-points)
