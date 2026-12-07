# Month Picker · 월 선택

- Slug: `month-picker` · Kind: component · Category: `special-input` (Special input)
- Summary: Choosing only a year and a month, without a day.
- Summary (ko): 일자 없이 연도와 월만 선택

A month picker lets people page through years and press one of twelve months to choose a year and month only. It's for places that don't need a day, such as billing, statements, and monthly reports.

## When to use

- Monthly billing, statements, or reports.
- Only a year and month are needed, as with card expiry dates.
- Months that haven't come yet can't be chosen.

## When not to use

- A day is needed too (use a date picker).
- Only the last few months matter (use a select or chips).
- The range of years is very wide.

## Accessibility

- Include the year in month button names ("October 2026") and announce the selection with aria-pressed.
- Months that haven't come yet and the next-year button are disabled.
- The year display reads the changed year with aria-live.
- Put the target year in the previous and next year button names.

## Alternatives

- [Select](select.md) — Choosing only among the last few months.
- [Date Picker](date-picker.md) — Choosing down to the day.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/month-picker)
