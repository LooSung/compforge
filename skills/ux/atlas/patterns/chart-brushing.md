# Chart Brushing · 차트 구간 선택

- Slug: `chart-brushing` · Kind: component · Category: `data-viz` (Data visualization)
- Summary: Dragging across a chart to narrow a linked list to that interval.
- Summary (ko): 차트를 드래그해 고른 구간으로 연결된 목록 좁히기

Chart brushing lets people drag across a chart to select a continuous interval. The interval is highlighted, and the list and totals that show the same data narrow to that period, so people pick a range by the shape of the graph.

## Origin

Brushing, as in sweeping a brush over the data, was introduced by Becker and Cleveland in 1987 as a way to highlight the same points across linked scatterplots.

## When to use

- People pick a notable period out of continuous values such as sales or traffic to look at it closely.
- A chart and a list or total show the same data, so a selection in one must be followed by the other.
- Choosing "this part" by the shape of the graph is faster than typing exact dates.

## When not to use

- People arrive knowing the exact dates they want (use a date range picker).
- There are only a few bars, which are easier to pick one by one.
- The chart is small on a touch screen where scrolling and dragging often collide (a keyboard and picker alternative is essential).

## Accessibility

- Dragging works only with a mouse or finger, so add a keyboard way to set the same range, such as start and end date pickers.
- Announce the selected period and its result (14 transactions and the total) with role="status" whenever the range changes.
- Mark the interval with a border and a stronger line, not only by dimming everything else, so it stays visible when colour contrast is weak.
- Offer a button that clears the selection and returns to the whole period, disabled while nothing is selected.

## Alternatives

- [Date Range Picker](date-range-picker.md) — Choosing exact start and end dates on a calendar.
- [Line Chart](line-chart.md) — Reading changes and single points without selecting an interval.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/chart-brushing)
