# Timeline · 타임라인

- Slug: `timeline` · Kind: component · Category: `list-table` (Lists and tables)
- Summary: A record in time order.
- Summary (ko): 시간순 기록

A timeline lines up events in time order along a vertical line. It shows what happened, where things stand now, and the steps still ahead in one column.

## When to use

- Delivery tracking or order status.
- Change history or activity logs.
- You also show the steps still ahead.

## When not to use

- Lists where content matters more than order (use a list).
- People move through the steps themselves (use a stepper).
- There are very many records (use a list grouped by date).

## Accessibility

- Convey the order with an ol list; the latest step has aria-current="step".
- Steps that haven't happened yet show "Upcoming" in words.
- Dots and lines are decorative, so they're aria-hidden.
- Times are shown in words too.

## Alternatives

- [Stepper / Step Indicator](stepper.md) — People advance through steps themselves.
- [Grouped List](grouped-list.md) — Grouping by date.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/timeline)
