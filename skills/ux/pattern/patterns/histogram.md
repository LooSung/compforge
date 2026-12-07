# Histogram · 히스토그램

- Slug: `histogram` · Kind: component · Category: `data-viz` (Data visualization)
- Summary: The shape of a distribution in equal-width bins.
- Summary (ko): 값을 같은 구간으로 나눠 분포의 모양 표시

A histogram splits many values into bins of equal width and shows how many fall in each as bars. The bins are continuous, so the bars touch, and changing the bin width shows how the same data can take different shapes.

## Origin

The term is credited to the statistician Karl Pearson, who first used it in the 1890s.

## When to use

- You look at how values spread, such as order amounts or response times.
- There are dozens of values or more.
- You check whether it's skewed or how many peaks it has.

## When not to use

- Comparing categories (use a column chart).
- There are only a few values.
- The relationship between two values (use a scatter plot).

## Accessibility

- Pointing at a bar shows its bin and count in text.
- The table view lists every bin and count.
- Values at both ends of the axis are written out.

## Alternatives

- [Column Chart](column-chart.md) — Comparing fixed categories.
- [Scatter Plot](scatter-plot.md) — Seeing the relationship between two values.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/histogram)
