# Column Chart · 세로 막대 그래프

- Slug: `column-chart` · Kind: component · Category: `data-viz` (Data visualization)
- Summary: Comparing ordered categories by vertical bar height.
- Summary (ko): 순서 있는 범주를 세로 막대 높이로 비교

A column chart compares ordered categories such as months or quarters by vertical bar height from zero. The scale stays the same when the period changes, so heights stay comparable, and pointing at a bar shows its value.

## When to use

- Comparing ordered items such as months or quarters.
- Item names are short.
- You compare on the same scale while changing the period.

## When not to use

- Item names are long (use a bar chart).
- Trends with many points (use a line chart).
- Showing composition (use a stacked bar chart).

## Accessibility

- Opening the table view shows every value as a table.
- Scale values are written out, so heights don't have to be guessed.
- With reduced motion, the height transition turns off.

## Alternatives

- [Bar Chart](bar-chart.md) — Long or many item names.
- [Histogram](histogram.md) — Seeing the distribution of values in bins.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/column-chart)
