# Bullet Chart · 불릿 차트

- Slug: `bullet-chart` · Kind: component · Category: `data-viz` (Data visualization)
- Summary: One metric against a target line and rating bands.
- Summary (ko): 한 지표를 목표선과 평가 구간에 견줘 표시

A bullet chart overlays the current value, a target line, and poor, fair, and good bands on a single bar. It takes less room than a gauge, so many metrics stack well, and the value and target are also written as text.

## Origin

Devised in 2005 by the data visualization expert Stephen Few to replace gauges on dashboards. Its thin, long bar is shaped like a bullet.

## When to use

- A dashboard holds several metrics with targets.
- There's no room for gauges.
- You show which rating band a value falls in.

## When not to use

- There's no target or standard (use a bar chart).
- There's only one metric to show large (use a gauge).
- Change over time (use a line chart).

## Accessibility

- Announce the value and target together with role="meter" and aria-valuetext.
- Rating bands are split only by shades of gray, so color doesn't carry a second meaning.
- The band thresholds are written out separately.

## Alternatives

- [Gauge](gauge.md) — Showing one metric large.
- [KPI Card](kpi-card.md) — Showing only the number and its change.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/bullet-chart)
