# Sparkline · 스파크라인

- Slug: `sparkline` · Kind: component · Category: `data-viz` (Data visualization)
- Summary: A small trend line inside a card or table.
- Summary (ko): 카드나 표 안의 작은 추세선

A sparkline shows a trend as a line the size of text, with no axes or ticks. It fits in a table cell or card next to a number, with a dot on the last value; exact values sit beside it as text.

## Origin

A name given by Edward Tufte, a researcher of statistical graphics, who defined it as a word-sized graphic.

## When to use

- You add a trend to each row of a table.
- Next to the number on a KPI card.
- You scan the trend of many items at a glance.

## When not to use

- Exact values must be read (use a line chart).
- Each row has a different scale, which could mislead.
- There are three points or fewer.

## Accessibility

- The SVG has role="img" with a description that includes the first and last values.
- The exact latest value sits as text in the next cell.
- Make clear through the layout that each row has its own scale, so only the shapes should be compared.

## Alternatives

- [Line Chart](line-chart.md) — Showing axes and values together.
- [KPI Card](kpi-card.md) — The current value and change matter more than the trend.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/sparkline)
