# Prize Wheel · 룰렛

- Slug: `prize-wheel` · Kind: component · Category: `rewards` (Events and rewards)
- Summary: A prize wheel that slows to a stop on a result set in advance.
- Summary (ko): 정해 둔 결과로 천천히 멈추는 경품 돌림판

Pressing the button spins a wheel that slows to a stop on a prize. The result is set before it spins and announced only once it stops, with the spins left shown alongside.

## When to use

- Handing out small rewards over a fixed number of chances, such as a few a day.
- Building anticipation over the seconds before the result.
- Making taking part in an event fun in itself.

## When not to use

- Paid spins (check gambling regulations).
- The odds are not disclosed (publish the chance of each prize).
- Results that matter (keep draw results on a result screen and in records).

## Accessibility

- Announce the result once in role="status" after the wheel stops.
- With reduced motion, the wheel lands on the result without spinning.
- Name the wheel image with the list of prizes so people know what is on it.

## Alternatives

- [Scratch Card](scratch-card.md) — Letting people scratch to see the result themselves.
- [Confetti](confetti.md) — Celebrating the winning moment in a big way.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/prize-wheel)
