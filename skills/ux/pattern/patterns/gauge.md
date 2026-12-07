# Gauge · 게이지

- Slug: `gauge` · Kind: component · Category: `data-viz` (Data visualization)
- Summary: The current value in a range, with a target.
- Summary (ko): 범위 안의 현재 값과 목표 표시

A gauge shows where the current value sits in a fixed range as a half-circle bar. A target, if any, is marked on the scale, and the value and range are also written as text. The bar grows smoothly when the value changes.

## When to use

- A single value with a fixed minimum and maximum.
- You compare it with a target or standard.
- People scan states quickly on a dashboard.

## When not to use

- Task progress (use a progress bar).
- Several values are compared (use a bar chart).
- The range has no end.

## Accessibility

- Announce the value with role="meter" and aria-valuemin, max, now, and valuetext.
- Show the value, range, and target in text too.
- With reduced motion, the bar transition turns off.

## Alternatives

- [Progress Bar](progress-bar.md) — Showing how much of a task is done.
- [Progress Ring](progress-ring.md) — Fitting progress into a tight spot.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/gauge)
