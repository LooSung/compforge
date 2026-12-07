# Radar Chart · 방사형 차트

- Slug: `radar-chart` · Kind: component · Category: `data-viz` (Data visualization)
- Summary: Comparing strengths across several measures around a circle.
- Summary (ko): 여러 항목을 원 둘레에 놓아 강약 비교

A radar chart places several measures on the same scale as axes around a circle and joins the values into a shape. The shape shows strengths and weaknesses at a glance, and two shapes overlaid show where two subjects differ.

## When to use

- You look at several ratings of one subject, such as a product or player.
- There are 3 to 8 measures on the same scale (out of 5, for example).
- You compare the shape of two subjects' strengths and weaknesses.

## When not to use

- The measures have different units.
- Three or more subjects would overlap (use a bar chart).
- Precise value comparison matters (use a table).

## Accessibility

- The two series are told apart by the legend and different colors, with overlapping areas semi-transparent.
- Axis names are written as text.
- The table view lists every score with the maximum.

## Alternatives

- [Bar Chart](bar-chart.md) — Comparing values per measure precisely.
- [Data Table](data-table.md) — Comparing several subjects in numbers.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/radar-chart)
