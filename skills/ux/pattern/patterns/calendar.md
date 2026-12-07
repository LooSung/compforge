# Calendar · 캘린더

- Slug: `calendar` · Kind: component · Category: `special-input` (Special input)
- Summary: A monthly view of events.
- Summary (ko): 월 단위 일정 보기

A calendar shows a month with dots on days that have events, and lists a day's events when it's pressed. People see the shape of the month and the details of a day together.

## When to use

- Events tied to dates, such as team schedules, classes, or bookings.
- People need to see at a glance which days of the month are busy.
- People press a date to check its events.

## When not to use

- You only take a single date (use a date picker).
- Days are packed and times matter (use a week or day view).
- Events are sparse (a list is easier to read).

## Accessibility

- Put the count in date button names, such as "2 events", instead of relying on dots.
- Today is aria-current="date" and the chosen day aria-pressed.
- The month name and the event list below announce changes with aria-live.
- Previous and next month buttons have names.

## Alternatives

- [Date Picker](date-picker.md) — Taking a date as input.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/calendar)
