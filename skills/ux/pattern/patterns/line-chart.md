# Line Chart · 선 그래프

- Slug: `line-chart` · Kind: component · Category: `data-viz` (Data visualization)
- Summary: Following how a value changes along an ordered axis.
- Summary (ko): 순서 있는 축에서 값의 변화 추적

A line chart shows with a 2px line how values change along an ordered axis such as months or weeks. Moving the guide line with the pointer or the left and right arrows reads every series at that point in one line, and series names sit at the line ends and in the legend.

## Origin

William Playfair is known to have first drawn one in his 1786 book The Commercial and Political Atlas, showing changes in imports and exports.

## When to use

- You look at trends over time.
- You compare two or three series on the same axis, such as this year and last year.
- There are so many points that bars would be crowded.

## When not to use

- Comparing unordered items (use a bar chart).
- Two values with different units in one chart (split the chart).
- A small trend inside a card (use a sparkline).

## Accessibility

- With focus on the chart area, moving the point with ←/→ reads the values via aria-live.
- Series are told apart by the legend and names at the line ends, not color alone.
- Opening the table view shows every value as a table.

## Alternatives

- [Sparkline](sparkline.md) — Showing just a small trend without axes.
- [Bar Chart](bar-chart.md) — Comparing items by size.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/line-chart)
