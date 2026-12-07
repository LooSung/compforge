# Slope Chart · 기울기 차트

- Slug: `slope-chart` · Kind: component · Category: `data-viz` (Data visualization)
- Summary: Increases, decreases, and rank changes between two points in time.
- Summary (ko): 두 시점 사이의 증감과 순위 변화

A slope chart plots each item's values at two points in time on two vertical lines and joins them. Rising, falling, and crossing lines show changes and rank shifts at once, and pointing at an item fades the rest.

## Origin

A form Edward Tufte introduced in his 1983 book The Visual Display of Quantitative Information.

## When to use

- You compare only two points in time, such as last year and this year.
- You highlight items whose rank changed.
- There are 3 to 8 items.

## When not to use

- There are three or more points in time (use a line chart).
- There are so many items that the lines tangle.
- Only sizes at one point are compared (use a bar chart).

## Accessibility

- Values are written at both ends, so the slope doesn't have to be read.
- Rises and falls show by line direction along with color.
- Both values of every item are kept as a list for screen readers.

## Alternatives

- [Line Chart](line-chart.md) — Many points in time.
- [Bar Chart](bar-chart.md) — Comparing sizes at one point.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/slope-chart)
