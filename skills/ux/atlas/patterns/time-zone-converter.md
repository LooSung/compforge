# Time Zone Converter · 시간대 변환 시간 선택

- Slug: `time-zone-converter` · Kind: component · Category: `special-input` (Special input)
- Summary: Picking a time in one city and showing the same moment elsewhere.
- Summary (ko): 한 도시의 시간을 고르면 다른 도시의 날짜·시간을 함께 보여 주기

A time zone converter shows the same moment in other cities as a date and time are picked in a base city. Cities on another date say previous or next day, times outside working hours are marked, and the gap follows daylight saving for the chosen date.

## When to use

- Setting a meeting time for people in several countries.
- Bookings or broadcasts need to show local times.
- Time differences that cross midnight make mistakes likely.

## When not to use

- Everyone is in the same time zone (use a time picker).
- People only pick from fixed times (use time slots).
- Attendees' calendars need to be matched too (use a scheduling tool).

## Accessibility

- Give the time slider an aria-valuetext such as "Seoul 10:00".
- Write each city's date and time in text, including previous or next day.
- Mark times outside working hours with words, not colour alone.
- Say in the date field's label that it is the base city's date.

## Alternatives

- [Time Picker](time-picker.md) — Picking a time in a single time zone.
- [Time Slots](time-slots.md) — Choosing from fixed times.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/time-zone-converter)
