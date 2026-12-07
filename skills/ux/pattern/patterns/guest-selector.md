# Guest Selector · 인원 선택

- Slug: `guest-selector` · Kind: component · Category: `booking` (Booking)
- Summary: Counts adults, children and infants separately and stops at the room's limit.
- Summary (ko): 성인, 어린이, 유아를 나눠 세고 최대 인원에서 멈춤

A picker that counts guests by age group with minus and plus buttons. Adults never drop below one, and once the party reaches the room's limit it shows why it can't add more.

## When to use

- Stays, flights or shows where prices or rules differ by age.
- Each place has a maximum number of guests.
- Showing the party as a short summary inside a search bar.

## When not to use

- A single number with no groups (use a number stepper).
- Group bookings of dozens of people (typing is faster).
- Headcount that only gets recorded and doesn't change the price.

## Accessibility

- Name the minus and plus buttons by who they change, such as "Add child".
- Announce the count when it changes, and when it can't go higher, say why in a status message.
- The toggle button reports whether the panel is open with aria-expanded.

## Alternatives

- [Number Stepper](number-stepper.md) — Counting only one kind of thing.
- [Stay Search Bar](stay-search-bar.md) — Taking guests on one line with place and dates.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/guest-selector)
