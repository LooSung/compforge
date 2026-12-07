# Wheel Picker · 휠 피커

- Slug: `wheel-picker` · Kind: component · Category: `special-input` (Special input)
- Summary: Rolling a vertical wheel to choose a date or time.
- Summary (ko): 세로 휠을 굴려 날짜나 시간을 선택

A wheel picker lets people flick vertical columns with a finger and choose the value in the middle row. It's familiar on mobile screens that set several columns together, such as an alarm time.

## When to use

- Setting a time on mobile, as for alarms or timers.
- Two or three columns are chosen together.
- The values run in order.

## When not to use

- Desktop forms (a select or time picker is faster).
- There are a great many options (rolling takes long).
- The values have no order.

## Accessibility

- Each column is a named listbox whose value changes with ↑/↓.
- The middle value is announced with aria-selected and aria-activedescendant.
- CSS scroll snap stops on a row when released.
- Show the result as a sentence ("Your alarm rings at 7:30 AM").

## Alternatives

- [Time Picker](time-picker.md) — On desktop or within a form.
- [Select](select.md) — When there's only one column.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/wheel-picker)
