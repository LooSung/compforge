# Bubble Chart · 버블 차트

- Slug: `bubble-chart` · Kind: component · Category: `data-viz` (Data visualization)
- Summary: Comparing three values by position and circle size.
- Summary (ko): 위치와 원 크기로 세 값을 비교

A bubble chart places circles by two values and sizes their area by a third, comparing many items at once. Circles overlap semi-transparently with white outlines, and the one pointed at comes to the front and reads its values.

## When to use

- You look at three values together, such as price, sales, and review count.
- There are about 4 to 12 items.
- You see which area the large items cluster in.

## When not to use

- Small differences in circle size must be compared.
- There are so many items the circles overlap badly (use a scatter plot).
- There are only two values (use a scatter plot).

## Accessibility

- Circle size is proportional to area, not radius, so it doesn't exaggerate.
- Item names are written inside the circles, not left to color.
- Opening the table view shows every value as a table.

## Alternatives

- [Scatter Plot](scatter-plot.md) — Seeing only the relationship between two values.
- [Bar Chart](bar-chart.md) — Comparing one value precisely.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/bubble-chart)
