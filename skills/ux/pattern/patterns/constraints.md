# Constraints · 제약

- Slug: `constraints` · Kind: concept · Category: `ux-laws` (UX laws)
- Summary: Ruling out wrong choices from the start cuts mistakes.
- Summary (ko): 틀릴 수 있는 선택을 처음부터 막아 실수를 줄인다

The principle of narrowing what can be done to prevent mistakes up front. Rather than accepting a wrong value and asking people to fix it, values that can't be chosen are simply unavailable.

## Origin

Don Norman sorted them into physical, cultural, semantic and logical constraints in his 1988 book The Design of Everyday Things. Making a mistake impossible, like a plug that fits only one way, is the strongest kind.

## Example

Dates that are already booked are greyed out and cannot be picked, so guests never choose an impossible stay and hit an error later.

Source: Airbnb Help Center — https://www.airbnb.co.kr/help

## When to use

- A wrong value can be blocked before it is entered.
- Taking values with a set range, such as dates, quantities or formats.
- Putting conditions on actions that are hard to undo.

## When not to use

- Disabling things without saying why.
- Blocking rare cases so legitimate input becomes impossible.

## Accessibility

- Mark unavailable dates with aria-disabled and give the reason.
- Write why something is blocked as text, not only in colour.

## Alternatives

- [Postel's Law](postels-law.md) — Accepting input generously and cleaning it up.
- [Date Picker](date-picker.md) — Showing only the dates that can be chosen.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/constraints)
