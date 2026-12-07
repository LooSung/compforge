# Area Chart · 영역 그래프

- Slug: `area-chart` · Kind: component · Category: `data-viz` (Data visualization)
- Summary: Amounts over time as the area under a line.
- Summary (ko): 시간에 따른 양을 선 아래 면적으로 표시

An area chart fills under a line lightly to stress how much there is over time. It's drawn on an axis starting at zero, and moving the guide line with the pointer or the left and right arrows reads that day's value.

## When to use

- You stress the flow of an amount, such as visitors or revenue.
- There's one series.
- The size from zero is meaningful.

## When not to use

- Several series are compared (use a line chart).
- Small changes in a range far from zero (use a line chart).
- A small trend inside a card (use a sparkline).

## Accessibility

- With focus on the chart area, moving the date with ←/→ reads the value via aria-live.
- The area is lightly filled and drawn with a line for a clear edge.
- Opening the table view shows every value as a table.

## Alternatives

- [Line Chart](line-chart.md) — Comparing several series.
- [Sparkline](sparkline.md) — Showing just a trend in a small spot.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/area-chart)
