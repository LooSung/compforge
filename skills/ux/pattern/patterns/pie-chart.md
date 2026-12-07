# Pie Chart · 파이 차트

- Slug: `pie-chart` · Kind: component · Category: `data-viz` (Data visualization)
- Summary: The share of a few parts of a whole.
- Summary (ko): 전체를 이루는 몇 개 항목의 비중

A pie chart divides a circle into slices by each part's share. Large slices carry their percentage directly, and the legend lists values and percentages. Pointing at a slice or legend entry leaves only that part at full strength.

## Origin

Credited to William Playfair, who first drew one in 1801. It means slicing a circle like a pie.

## When to use

- There are two to four items that add up to 100%.
- You show a big difference, such as whether one item is more than half.
- There's no need for a number in the middle.

## When not to use

- There are more than five items (use a bar chart).
- Comparing slices of similar size.
- Showing the total in the middle (use a donut chart).

## Accessibility

- Legend items are buttons, so Tab moves through them and highlights each slice.
- The legend writes values and percentages, so it reads without the slices.
- A 2px white line between slices keeps edges visible even with similar colors.

## Alternatives

- [Donut Chart](donut-chart.md) — Showing the total in the middle.
- [Stacked Bar Chart](stacked-bar-chart.md) — Viewing the composition of several periods side by side.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/pie-chart)
