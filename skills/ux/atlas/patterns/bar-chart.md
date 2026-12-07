# Bar Chart · 막대 그래프

- Slug: `bar-chart` · Kind: component · Category: `data-viz` (Data visualization)
- Summary: Comparing sizes across categories by length.
- Summary (ko): 범주별 크기를 길이로 비교

A bar chart compares split categories such as weekdays or regions by bar length starting at zero. Names and values are written as text so it reads without the bars, and bars ease to their new length when the data changes.

## Origin

Credited to William Playfair of Scotland, who first used it in his 1786 book The Commercial and Political Atlas. The line chart debuted in the same book.

## When to use

- You compare the sizes of items with each other.
- There are about 3 to 12 items.
- You compare on the same scale while changing the period.

## When not to use

- Change over time (use a line chart).
- Shares of a whole (use a donut chart or a stacked bar chart).
- Emphasizing a single number (use a KPI card).

## Accessibility

- Each item is a list entry with a name and value, so the numbers are read as they are.
- The bars are aria-hidden decoration, and color carries no meaning.
- With reduced motion, the length transition turns off.

## Alternatives

- [Stacked Bar Chart](stacked-bar-chart.md) — Also showing the makeup inside each bar.
- [Line Chart](line-chart.md) — Seeing change along an ordered axis.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/bar-chart)
