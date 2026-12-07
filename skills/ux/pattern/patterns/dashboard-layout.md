# Dashboard Layout · 대시보드 레이아웃

- Slug: `dashboard-layout` · Kind: component · Category: `layout` (Layout)
- Summary: Metric cards and charts in reading order.
- Summary (ko): 지표 카드와 차트를 읽는 순서대로 배치

A dashboard layout puts the most important numbers in cards at the top, a chart of their trend in the middle, and a detailed table at the bottom. Changing the period updates everything together.

## Origin

Originally the board at the front of a carriage that stopped mud from dashing up. Through car instrument panels, it came to mean a screen for seeing many states at a glance.

## When to use

- Screens for regularly checking metrics such as sales or visits.
- It should read in the order summary, trend, details.
- People change the period to compare.

## When not to use

- There are only one or two metrics (one card is enough).
- Task-focused screens.
- You'd line up every chart at the same size (importance is lost).

## Accessibility

- Metric cards are a list, so their count is read along with them, and changes are written as "up" or "down".
- Arrows and colors are supporting cues, so they're aria-hidden.
- Charts say what they show in a figcaption.
- Period buttons announce their state with aria-pressed.

## Alternatives

- [Data Table](data-table.md) — Comparing detailed numbers.
- [Bento Grid](bento-grid.md) — Grouping cells of different importance.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/dashboard-layout)
