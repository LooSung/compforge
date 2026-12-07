# Waffle Chart · 와플 차트

- Slug: `waffle-chart` · Kind: component · Category: `data-viz` (Data visualization)
- Summary: Showing a share as counts in a 100-cell grid.
- Summary (ko): 100칸 격자로 비율을 개수처럼 표시

A waffle chart fills cells of a 10×10 grid, each worth 1%. It reads as counts, such as 68 out of 100 people, which works for people who find percentages unfamiliar, and the legend lists every share as text.

## When to use

- You convey a single share simply, such as a survey result.
- You want a share to feel like a number of people.
- There are one to three items.

## When not to use

- Shares precise to decimals (show the number).
- There are four or more items (use a bar chart).
- Comparing the shares of several groups (use a stacked bar chart).

## Accessibility

- The grid is aria-hidden, and the legend lists every share in text.
- Cells fill in the same order as the legend.
- It says in words what one cell is worth.

## Alternatives

- [Pie Chart](pie-chart.md) — Showing a share as slices.
- [Stacked Bar Chart](stacked-bar-chart.md) — Comparing several groups side by side.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/waffle-chart)
