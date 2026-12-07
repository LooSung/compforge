# Box Plot · 상자 그림

- Slug: `box-plot` · Kind: component · Category: `data-viz` (Data visualization)
- Summary: Summarizing a distribution with the median, the middle 50%, and the range.
- Summary (ko): 중앙값, 가운데 50%, 범위로 분포 요약

A box plot draws each group's middle half as a box, its median as a line, its usual range as whiskers, and anything far outside as dots. It compares spread and skew across groups side by side, which an average alone can't show.

## Origin

Introduced in the 1970s by the statistician John Tukey for exploratory data analysis. Its box and whiskers give it the name box-and-whisker plot.

## When to use

- You compare the spread of groups such as regions or weekdays.
- You check for values far from the rest.
- Data an average alone could misrepresent.

## When not to use

- Showing it to people unfamiliar with box plots (use a histogram).
- There are only a few values (show them all as dots).
- The distribution has two or more peaks (use a histogram).

## Accessibility

- Pointing at it shows the median and the middle 50% range in text.
- The table view lists each group's five numbers and its outliers.
- Boxes and outliers are drawn with different shapes and colors.

## Alternatives

- [Histogram](histogram.md) — Looking closely at the shape of one group's distribution.
- [Scatter Plot](scatter-plot.md) — Showing every single value.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/box-plot)
