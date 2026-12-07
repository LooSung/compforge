# Fare Calendar · 항공권 가격 달력

- Slug: `fare-calendar` · Kind: component · Category: `special-input` (Special input)
- Summary: Showing each day's lowest fare so dates can be compared before choosing.
- Summary (ko): 날짜마다 최저가를 보여 주어 고르기 전에 비교

A fare calendar shows the lowest price in every date cell. People compare days at a glance before pressing anything, the cheapest day is labelled in words, and choosing a day updates the trip and price below.

## When to use

- Prices vary a lot by date, as with flights, trains or stays.
- Many people can shift their dates a little.
- You want to save people from opening each date and coming back.

## When not to use

- The date is fixed, so comparing prices means nothing (use a date picker).
- The price is the same every day.
- Cells would be too small to read prices on a narrow screen (consider a list of dates with prices).

## Accessibility

- Name each date button with the date, weekday and price ("Saturday 12 December, ₩84,000"), adding "lowest fare" where it applies.
- Mark the cheapest day with a "Lowest" label, not green alone.
- Keep sold-out days in place but disabled, and write "Sold out".
- Announce the chosen date and price with role="status".

## Alternatives

- [Date Range Picker](date-range-picker.md) — Choosing departure and return together.
- [Calendar](calendar.md) — Showing schedules or events by date.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/fare-calendar)
