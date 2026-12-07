# Venn Diagram · 벤 다이어그램

- Slug: `venn-diagram` · Kind: component · Category: `data-viz` (Data visualization)
- Summary: Where two or three sets overlap, and the count in each region.
- Summary (ko): 두세 집합이 겹치는 부분과 각 영역의 수

A Venn diagram overlaps two or three circles and writes the count in each region the overlaps create. The circles stay the same size so the numbers tell the size; choosing a set in the legend highlights its circle and reads its total.

## Origin

Named after the English logician John Venn, who introduced it in 1880.

## When to use

- You show how much two or three groups overlap.
- The intersection matters, as with overlapping consents or repeat purchases.
- You show the exact count in each region too.

## When not to use

- There are four or more sets.
- Overlap ratios must be compared precisely by area.
- Comparing groups that don't overlap (use a bar chart).

## Accessibility

- Legend buttons announce the selected state with aria-pressed.
- The total of the chosen set is read via aria-live.
- Every region's count is also kept as a list for screen readers.

## Alternatives

- [Stacked Bar Chart](stacked-bar-chart.md) — Comparing composition without overlap.
- [Bubble Chart](bubble-chart.md) — Comparing amounts by circle size.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/venn-diagram)
