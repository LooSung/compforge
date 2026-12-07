# Date Input · 날짜 직접 입력

- Slug: `date-input` · Kind: component · Category: `special-input` (Special input)
- Summary: Typing a date in a set format and checking it.
- Summary (ko): 정해진 형식으로 날짜를 입력하고 확인
- Compare: [Date Input / Date Picker](../comparisons/date-input-date-picker.md)

A date input adds the dots as people type only digits in YYYY.MM.DD format, and checks that the date exists once it's complete. For distant dates such as a birthday, it's much faster than paging through a calendar.

## When to use

- Distant dates such as a birth date or issue date.
- People already know the date.
- Desktop forms where typing is fast.

## When not to use

- Nearby dates where the weekday matters (use a date picker).
- A few options such as today or tomorrow are enough (use quick date chips).
- International services where date order varies by country (show the format clearly).

## Accessibility

- Always show the format (YYYY.MM.DD) in a hint, not only in the placeholder.
- Check when focus leaves and report errors such as "That date doesn't exist" with aria-invalid.
- Use inputmode="numeric" and autocomplete="bday" for the number pad and autofill.
- After an error appears, re-check while people type.

## Alternatives

- [Date Picker](date-picker.md) — Picking a nearby date on a calendar.
- [Input Mask](input-mask.md) — Number formats other than dates.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/date-input)
