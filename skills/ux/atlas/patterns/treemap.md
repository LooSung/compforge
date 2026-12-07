# Treemap · 트리맵

- Slug: `treemap` · Kind: component · Category: `data-viz` (Data visualization)
- Summary: Comparing sizes by dividing a rectangle by area.
- Summary (ko): 전체를 사각형 면적으로 나눠 크기 비교

A treemap divides a rectangle into smaller rectangles by each item's value. Laying out large items first, close to square, makes areas easy to compare, and roomy cells carry their name and value directly.

## Origin

Devised by Ben Shneiderman in the early 1990s to see which folders took up space on a hard disk. It means laying out a tree structure like a map.

## When to use

- Many items make up a whole, such as storage or a budget.
- You show which items take up most of it.
- There are more than five items, too many for a pie chart.

## When not to use

- Similar sizes must be compared precisely (use a bar chart).
- Change over time (use an area chart).
- There are only two or three items (use a pie chart).

## Accessibility

- Items are told apart by the names and values in the cells, not color.
- Small cells read their name and share when pointed at.
- The table view lists every item and share.

## Alternatives

- [Pie Chart](pie-chart.md) — There are only a few items.
- [Bar Chart](bar-chart.md) — Precise size comparison matters.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/treemap)
