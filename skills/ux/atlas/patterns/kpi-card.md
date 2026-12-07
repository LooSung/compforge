# KPI Card · KPI 카드

- Slug: `kpi-card` · Kind: component · Category: `data-viz` (Data visualization)
- Summary: A key metric and its change against a comparison period.
- Summary (ko): 핵심 지표와 비교 기간의 증감

A KPI card shows one key number large on a dashboard together with its change and what it's compared with. An arrow, a sign, and the words up or down show the direction, and the color depends on whether the change is good or bad for that metric.

## When to use

- Key metrics at the top of a dashboard.
- You compare with last week or last month.
- One number is enough without a chart.

## When not to use

- The shape of the trend matters (use a line chart or sparkline).
- You can't state the basis of comparison.
- There are ten or more metrics and a table would be better.

## Accessibility

- The card is a section named after the metric.
- Changes are read as words, such as "Up 12% from last week", instead of arrows.
- Good and bad are stated in words along with color, not color alone.

## Alternatives

- [Sparkline](sparkline.md) — Adding the trend next to the number.
- [Description List](description-list.md) — Listing several values with their names.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/kpi-card)
