# Heatmap · 히트맵

- Slug: `heatmap` · Kind: component · Category: `data-viz` (Data visualization)
- Summary: Showing where values cluster by color depth in a grid.
- Summary (ko): 격자의 색 농도로 값의 분포 표시

A heatmap shades cells where two dimensions meet, such as weekday and hour, in depths of one color to show where values cluster. Pointing at a cell or moving with the arrows outlines it and reads the exact value, with a color scale legend below.

## When to use

- The distribution across two dimensions, such as weekday × hour.
- You look for patterns of high and low.
- There are too many cells to write every number.

## When not to use

- Exact values must be compared (use a table or a bar chart).
- There are only a few cells.
- Positive and negative values mix (it needs a two-color diverging scale).

## Accessibility

- With focus on the grid, moving between cells with the arrows reads the value via aria-live.
- Size is shown only by the lightness of one color, so the order is visible even with color vision deficiency.
- Opening the table view shows every value as a table.

## Alternatives

- [Data Table](data-table.md) — Comparing exact numbers.
- [Bar Chart](bar-chart.md) — Splitting by only one dimension.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/heatmap)
