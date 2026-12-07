# Donut Chart · 도넛 차트

- Slug: `donut-chart` · Kind: component · Category: `data-viz` (Data visualization)
- Summary: The share of each part of a whole.
- Summary (ko): 전체를 이루는 항목의 비중

A donut chart shows the share of a few parts of a whole as ring segments. The total sits in the middle and changes to a part's share when its segment or legend entry is pointed at. The legend lists values and percentages, and "other" stays gray.

## When to use

- There are two to four items that add up to 100%.
- You stress how much of the whole one item takes.
- You show the total and the composition together.

## When not to use

- There are more than five items (use a bar chart).
- Comparing segments of similar size.
- Composition changing over time (use a stacked bar chart).

## Accessibility

- Legend items are buttons, so Tab moves through them and highlights each segment.
- The legend writes values and percentages, so it reads without the ring.
- A 2px gap between segments keeps edges visible even with similar colors.

## Alternatives

- [Stacked Bar Chart](stacked-bar-chart.md) — Viewing the composition of several periods side by side.
- [Bar Chart](bar-chart.md) — Comparing similar sizes precisely.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/donut-chart)
