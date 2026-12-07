# Countdown · 마감 타이머

- Slug: `countdown` · Kind: component · Category: `pricing-display` (Prices and discounts)
- Summary: Time left until the real end time.
- Summary (ko): 실제 종료 시각까지 남은 시간

A countdown shows the time left until a fixed end time, by the second. It states the end date and time along with what's left, and when time runs out it says the offer has ended instead of starting over.

## When to use

- Offers with a fixed end time, such as a flash sale.
- Booking or application deadlines are close.
- Time is really limited, as with a payment hold.

## When not to use

- Fake deadlines that restart on refresh (see fake urgency).
- There are days left until the deadline (show the date only).
- Screens with no reason to pressure people.

## Accessibility

- The numbers changing every second are aria-hidden, and the end time is read as text.
- When it ends, announce it once with role="status".
- Show the time left in words and numbers, not relying on color.

## Alternatives

- [Fake Urgency](fake-urgency.md) — Seeing why a restarting timer is a problem.
- [Low Stock Indicator](low-stock-indicator.md) — When quantity, not time, is limited.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/countdown)
