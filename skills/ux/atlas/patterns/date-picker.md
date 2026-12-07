# Date Picker · 날짜 선택

- Slug: `date-picker` · Kind: component · Category: `special-input` (Special input)
- Summary: Choosing a day on a calendar.
- Summary (ko): 달력에서 하루 고르기
- Compare: [Date Input / Date Picker](../comparisons/date-input-date-picker.md), [Dropdown / Picker](../comparisons/dropdown-picker.md)

A date picker opens a calendar from a button and lets people choose a day while seeing the whole month. Weekdays and weeks are visible together, which makes nearby dates easy to pick.

## When to use

- People choose a nearby date for a visit, booking, or delivery.
- The day of the week matters.
- You need to show dates that can't be chosen (past days, holidays).

## When not to use

- Distant dates such as a birthday (use a date input).
- A few options such as today or tomorrow are enough (use quick date chips).
- People choose a period (use a date range picker).

## Accessibility

- The button opens the calendar with aria-haspopup="dialog", and focus returns to it on close.
- The calendar is role="grid": the arrows move by a day or a week, and Page Up/Down by a month.
- Date button names are full dates such as "Wed, November 25", and today has aria-current="date".
- Unavailable days are announced with aria-disabled, and Esc closes the calendar.

## Alternatives

- [Date Input](date-input.md) — Typing a distant date quickly.
- [Quick Date Chips](quick-date-chips.md) — A few commonly used dates.
- [Date Range Picker](date-range-picker.md) — Choosing a start and end date together.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/date-picker)
