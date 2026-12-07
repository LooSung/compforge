# Bundle Deal · 묶음 할인

- Slug: `bundle-deal` · Kind: component · Category: `pricing-display` (Prices and discounts)
- Summary: Showing from how many items, and by how much, the price drops.
- Summary (ko): 몇 개부터 얼마가 싸지는지 표시

A bundle deal is a quantity picker that calculates right away when the bundle discount starts and what the price becomes. Below the threshold, it says how many more to add; once it applies, the original total is shown struck through.

## When to use

- Consumables discounted from two or three units.
- The unit price changes with quantity.
- You show the total before adding to the cart.

## When not to use

- The unit price is the same regardless of bundling (use a quantity stepper).
- You'd push people to add quantities they don't want.
- Sets that bundle different products.

## Accessibility

- The minus and plus buttons have names and become disabled at their limits.
- The total is read via aria-live whenever it changes.
- Whether the discount applies is stated in words, not color.

## Alternatives

- [Number Stepper](number-stepper.md) — Choosing a quantity without a discount.
- [Free Shipping Progress](free-shipping-progress.md) — When the order amount, not quantity, is the threshold.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/bundle-deal)
