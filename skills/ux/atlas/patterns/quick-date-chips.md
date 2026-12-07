# Quick Date Chips · 빠른 날짜 선택 칩

- Slug: `quick-date-chips` · Kind: component · Category: `special-input` (Special input)
- Summary: Choosing common dates such as today, tomorrow, or this weekend in one tap.
- Summary (ko): 오늘, 내일, 이번 주말처럼 자주 쓰는 날짜를 바로 선택

Quick date chips show the dates people choose most, such as today, tomorrow, and this weekend, as chips they can pick in one tap. Any other date can be chosen right below.

## When to use

- Most choices are nearby dates, such as a delivery date or deadline.
- Mobile screens where opening a calendar is a hassle.
- People think of dates in words (this weekend).

## When not to use

- Dates are spread evenly (use a date picker).
- Distant dates (use a date input).
- It would be unclear which date a chip means (show the real date too).

## Accessibility

- Chips are aria-pressed buttons, so the chosen chip is read out.
- Show the result again as a real date, such as "Arrives Sat, November 28", so people can check what "this weekend" means.
- Other dates are chosen with a native date input.
- Group the chips with role="group" and a name.

## Alternatives

- [Date Picker](date-picker.md) — Choosing any day on a calendar.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/quick-date-chips)
