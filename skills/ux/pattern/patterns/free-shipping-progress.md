# Free Shipping Progress · 무료배송 진행 바

- Slug: `free-shipping-progress` · Kind: component · Category: `pricing-display` (Prices and discounts)
- Summary: How much more until free shipping.
- Summary (ko): 무료배송까지 남은 금액

A free shipping progress bar shows how much the cart is short of the free shipping threshold, as an amount and a bar. The amount shrinks with each item added, and past the threshold it changes to free shipping.

## When to use

- Shipping is free above a certain amount.
- Next to the cart and product recommendations.
- The remaining amount is small enough to be worth filling.

## When not to use

- Every order ships free.
- The threshold is so high the bar is nearly empty.
- Shipping costs differ greatly by region.

## Accessibility

- The bar is a progress element with a name.
- The remaining amount is also shown in words and announced via aria-live.
- Past the threshold, it says free shipping in words along with the color change.

## Alternatives

- [Progress Bar](progress-bar.md) — Showing task progress.
- [Bundle Deal](bundle-deal.md) — When quantity, not amount, is the threshold.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/free-shipping-progress)
