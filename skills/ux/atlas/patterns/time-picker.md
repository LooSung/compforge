# Time Picker · 시간 선택

- Slug: `time-picker` · Kind: component · Category: `special-input` (Special input)
- Summary: Choosing hours and minutes.
- Summary (ko): 시와 분 고르기

A time picker sets a time by choosing the hour and the minute separately. Showing only the allowed range, such as opening hours, and fixed steps, such as every 10 minutes, keeps wrong times out.

## When to use

- Times at fixed intervals, such as pickup or visits.
- The range is fixed, as with opening hours.
- It must look like the other inputs in a form.

## When not to use

- Availability differs by time (use time slots).
- A screen for rolling to a value on a phone, like an alarm (use a wheel picker).
- Any minute can be entered freely (use input type=time).

## Accessibility

- Group it with fieldset and legend, with a hidden label on each of the hour and minute selects.
- They're native selects, so phones open the operating system's picker.
- Only valid values are offered, so no error message is needed.
- Show the chosen time again as a sentence.

## Alternatives

- [Time Slots](time-slots.md) — Choosing only bookable times.
- [Wheel Picker](wheel-picker.md) — Rolling to a value on mobile.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/time-picker)
