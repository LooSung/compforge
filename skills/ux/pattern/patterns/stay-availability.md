# Stay Availability · 연속 숙박 가능일 선택

- Slug: `stay-availability` · Kind: component · Category: `special-input` (Special input)
- Summary: After check-in, leaving only check-outs that do not cross a sold-out night.
- Summary (ko): 체크인 뒤에는 매진된 밤을 건너지 않는 체크아웃만 남기기

Stay availability picks check-in and check-out against a property's night-by-night inventory. Once check-in is chosen, only check-out dates reachable without crossing a sold-out night remain: if Saturday night is sold out, a Saturday check-out works but Sunday does not.

## When to use

- Inventory is counted per night (or per day), as with stays, campsites or rentals.
- One sold-out night in the middle makes a continuous stay impossible.
- A date whose night is sold out can still be a check-out date, so simply blocking it would be wrong.

## When not to use

- Any range can be chosen with no inventory (use a date range picker).
- Bookings are by the hour rather than by the day (use time slots).
- Only the number of nights matters, not the dates.

## Accessibility

- Add "sold out that night" to date button names, so people hear that check-in is impossible but check-out may work.
- While choosing check-out, disable unreachable dates and announce the last possible one with role="status".
- Mark check-in and check-out with the words, not colour alone.
- Offer a reset button to start over at any time.

## Alternatives

- [Date Range Picker](date-range-picker.md) — Choosing a start and end date without inventory rules.
- [Time Slots](time-slots.md) — Choosing time slots within a day.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/stay-availability)
