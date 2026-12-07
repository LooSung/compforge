# Relative Time · 상대 시간

- Slug: `relative-time` · Kind: component · Category: `indicator` (Indicators)
- Summary: A time written relative to now, such as "3 minutes ago".
- Summary (ko): "3분 전"처럼 지금 기준으로 적은 시각

Relative time writes a recorded time as "just now", "5 minutes ago" or "yesterday". People see at once how recent it is, and the exact time is a tap or a hover away.

## When to use

- Notifications, comments and messages, where recency matters.
- Knowing whether something is new matters more than the exact time.
- A list with many times that must stay short.

## When not to use

- Bookings, deadlines and payments, where the exact time is a promise.
- Old records (after a few weeks a date reads more easily).
- Pages that are saved or printed to read later.

## Accessibility

- Put the machine-readable date in the time element's dateTime.
- Do not leave the exact time only in the title; let people tap to see it too.
- Do not announce the text with aria-live as it changes over time.

## Alternatives

- [Timeline](timeline.md) — Showing what happened day by day.
- [Unread Indicator](unread-indicator.md) — Only marking whether an item is new.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/relative-time)
