# Seat Map · 좌석 선택기

- Slug: `seat-map` · Kind: component · Category: `special-input` (Special input)
- Summary: Picking free seats on the room's layout, reflected in the booking summary.
- Summary (ko): 배치도에서 빈 좌석을 골라 예매 내역에 바로 반영

A seat map lays out seats as they are in the theatre or cinema; people press free seats to pick or cancel them. Sold seats are marked with a symbol as well as colour, and the chosen seats and price update in the summary below.

## When to use

- Where a seat is located is the reason to pick it, as in cinemas, theatres and planes.
- Several people need seats next to each other, chosen in one go.
- The spread of free seats helps people choose a showing or section.

## When not to use

- Location does not matter and only the number of people does (a number input is enough).
- There are hundreds of seats, too small to press on one screen (choose a section first, then zoom in).
- Seating is unassigned.

## Accessibility

- Make each seat a toggle button (aria-pressed) named by its code and state, such as "C4 available".
- Mark sold seats with a symbol such as × as well as grey.
- Move between seats with the arrow keys and keep only one seat in the tab order, so one Tab press passes the whole map.
- Announce the chosen seats and price with role="status" so every press is read out.

## Alternatives

- [Time Slots](time-slots.md) — Choosing a time slot rather than a seat.
- [Multi-select](multi-select.md) — Choosing several items whose position does not matter.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/seat-map)
