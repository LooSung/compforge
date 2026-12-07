# Date Range Picker · 기간 선택

- Slug: `date-range-picker` · Kind: component · Category: `special-input` (Special input)
- Summary: Choosing a start date and an end date.
- Summary (ko): 시작일과 종료일 고르기

A date range picker selects a period by pressing a start date and then an end date on the calendar. Like a hotel check-in and check-out, it shows both dates and the days between.

## When to use

- People book a period, such as a stay or a rental car.
- The length of the period (how many nights) matters.
- Unavailable days need to show as well.

## When not to use

- Only one day is chosen (use a date picker).
- Fixed periods such as this month or the last 7 days (use chips or a select).
- Long periods spanning years (use two date inputs).

## Accessibility

- Add roles such as "check-in", "check-out", and "night" to date button names so the period is stated in words.
- The start and end dates announce their selection with aria-pressed.
- A summary below announces, with aria-live, the next date to choose and the result.
- Past dates are disabled.

## Alternatives

- [Date Picker](date-picker.md) — Choosing a single day.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/date-range-picker)
