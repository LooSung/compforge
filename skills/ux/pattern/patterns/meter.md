# Meter · 사용량 미터

- Slug: `meter` · Kind: component · Category: `indicator` (Indicators)
- Summary: How much of a fixed range is used, such as storage.
- Summary (ko): 저장 공간처럼 정해진 범위 안의 현재 양

A meter shows as a bar how full a fixed amount is, such as storage or a monthly quota. As it nears the limit, the colour and a message warn ahead of time.

## When to use

- Showing an amount with a limit, such as storage or monthly usage.
- Warning ahead of time as the limit gets close.
- Showing at a glance how full it is, alongside the number.

## When not to use

- How far a task has moved toward done (use a progress bar).
- Values with no limit (just write the number).
- Comparing the size of several items (use a bar chart).

## Accessibility

- Give role="meter" its minimum, maximum and current value, and read the unit with aria-valuetext.
- Warn in words too, such as "Almost out of space", not with colour alone.
- Put the warning in role="status" so it is read when the value changes.

## Alternatives

- [Progress Bar](progress-bar.md) — Showing how much of a task is done.
- [Password Strength Meter](password-strength-meter.md) — Rating the quality of an input in steps.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/meter)
