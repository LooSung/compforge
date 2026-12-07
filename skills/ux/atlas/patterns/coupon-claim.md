# Coupon Claim · 쿠폰 받기

- Slug: `coupon-claim` · Kind: component · Category: `pricing-display` (Prices and discounts)
- Summary: A card for claiming a coupon after seeing its terms.
- Summary (ko): 조건을 보고 쿠폰을 받는 카드

A coupon claim card writes the discount and its conditions right on the coupon and lets people claim it with one button. Afterward, the button changes to Claimed and can't be pressed again, and it says where to use it.

## When to use

- Coupons with a minimum order, period, or scope.
- Letting people claim one in advance on a product or event page.
- Claimed coupons are used at checkout.

## When not to use

- Discounts applied automatically with no conditions.
- The conditions are too long to fit on the card (link to details).
- A code must be typed in (use an input field).

## Accessibility

- The card is a section named after the coupon, read as a group.
- After claiming, the button becomes disabled and its name changes to Claimed.
- The conditions are a list, read one by one.

## Alternatives

- [Discount Badge](discount-badge.md) — Showing the result of applying a coupon.
- [Hidden Costs](hidden-costs.md) — Seeing the problem with revealing conditions later.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/coupon-claim)
