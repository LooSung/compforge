# Stacked Bar Chart · 누적 막대 그래프

- Slug: `stacked-bar-chart` · Kind: component · Category: `data-viz` (Data visualization)
- Summary: Comparing totals and their makeup within bars.
- Summary (ko): 막대 안에서 전체와 구성을 함께 비교

A stacked bar chart splits each bar into parts in the same order to show the total and its makeup together. As counts, bar length compares totals; as percentages, equal-length bars compare composition. Parts are separated by 2px gaps and show their values on hover.

## When to use

- The total and its makeup both change from period to period.
- There are two or three parts.
- You compare composition side by side across several bars.

## When not to use

- There are more than four parts (group them as other).
- The sizes of middle segments must be compared precisely (split them into a bar chart).
- Only one whole's composition is shown (use a donut chart).

## Accessibility

- The legend lists every series name, stacked in the same order.
- Opening the table view shows every value as a table.
- A 2px gap between segments keeps edges visible even with similar colors.

## Alternatives

- [Bar Chart](bar-chart.md) — Comparing items one by one.
- [Donut Chart](donut-chart.md) — Showing the composition of a single whole.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/stacked-bar-chart)
