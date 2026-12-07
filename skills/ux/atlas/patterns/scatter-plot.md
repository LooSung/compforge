# Scatter Plot · 산점도

- Slug: `scatter-plot` · Kind: component · Category: `data-viz` (Data visualization)
- Summary: The relationship between two values, and outliers.
- Summary (ko): 두 값의 관계와 동떨어진 점

A scatter plot places dots by two values, one across and one up, to see whether they grow together and which dots stand apart. Pointing anywhere reads the nearest dot, and turning on the average lines splits the plot into four quadrants.

## When to use

- You look at the relationship between two values (distance and time, price and sales).
- You look for outliers.
- There are dozens of points or more.

## When not to use

- Change along an ordered axis (use a line chart).
- You'd show a third value too (use a bubble chart).
- There are only a few points (use a table).

## Accessibility

- It finds the nearest point, so people don't have to hit a small dot exactly.
- Points have white outlines so each shows even when overlapping.
- Opening the table view shows every point as a table.

## Alternatives

- [Bubble Chart](bubble-chart.md) — Adding a third value as circle size.
- [Line Chart](line-chart.md) — Seeing change in time order.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/scatter-plot)
