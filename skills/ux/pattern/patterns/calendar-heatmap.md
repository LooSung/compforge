# Calendar Heatmap · 달력 히트맵

- Slug: `calendar-heatmap` · Kind: component · Category: `data-viz` (Data visualization)
- Summary: Daily values as shading in calendar cells.
- Summary (ko): 날짜별 값을 달력 칸의 농도로 표시

A calendar heatmap lays a month or a year out in cells by weekday and week and shades each day's value in depths of one color. Consistency and weekly rhythms in things like exercise or journaling stand out, and pointing at a cell or moving with the arrows reads that day's value.

## When to use

- You show consistency in habit or activity records.
- You look for weekly rhythms.
- There are daily values for a month or more.

## When not to use

- Exact values are compared (use a bar chart).
- The distribution across two non-date dimensions (use a heatmap).
- There are values for only a few days.

## Accessibility

- With focus on the calendar, moving between dates with the arrows reads the value via aria-live.
- Days without a value are also stated in words, as rest days.
- Size is shown only by the lightness of one color, so the order is visible even with color vision deficiency.

## Alternatives

- [Heatmap](heatmap.md) — The distribution across two dimensions, such as weekday and hour.
- [Column Chart](column-chart.md) — Comparing daily values precisely.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/calendar-heatmap)
