# Comparison Table · 상품 비교 표

- Slug: `comparison-table` · Kind: component · Category: `list-table` (Lists and tables)
- Summary: The specs of chosen products side by side in columns.
- Summary (ko): 고른 상품들의 사양을 열로 나란히 비교

A comparison table puts chosen products in columns and their specs in rows, so the same spec lines up across products. Turning on "differences only" hides the rows where every product is the same.

## When to use

- Comparing two to four products picked from the cart or wish list, spec by spec.
- The same spec must line up for differences to show.
- Many specs, where hiding identical rows leaves only the ones that decide.

## When not to use

- Comparing a service's plans feature by feature (use a pricing plan comparison).
- More than five products (narrow them down with filters first).
- Phones where columns slide off the screen (compare two at a time).

## Accessibility

- Product names are column headers (scope="col") and spec names are row headers (scope="row").
- Write yes and no in words, not just symbols, so they are read.
- Make "Differences only" a checkbox so its on state is announced.

## Alternatives

- [Pricing Plan Comparison](pricing-plan-comparison.md) — Comparing the features of service plans.
- [Data Table](data-table.md) — Sorting and filtering many items.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/comparison-table)
