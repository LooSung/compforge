# Lowest Price Label · 최저가 표시

- Slug: `lowest-price-label` · Kind: component · Category: `pricing-display` (Prices and discounts)
- Summary: A lowest price that states its comparison period and scope.
- Summary (ko): 비교 기간과 범위를 밝힌 최저가

A lowest price label lets people check which period and scope the comparison covers. The badge stays short, and pressing See basis expands the comparison period and conditions.

## When to use

- It's the lowest selling price within a recent period.
- The comparison scope differs between sellers.
- Shoppers want to check the basis.

## When not to use

- You can't state the comparison period or scope.
- It only means on sale (use a discount badge).
- It would be on every product and mean nothing.

## Accessibility

- See basis is a button with aria-expanded and aria-controls.
- The closed basis list is hidden, so it isn't read.
- The badge text keeps enough contrast with its background.

## Alternatives

- [Discount Badge](discount-badge.md) — Showing the discount against a reference price.
- [Strikethrough Price](strikethrough-price.md) — Showing it with the previous price.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/lowest-price-label)
