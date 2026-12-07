# Count Up · 숫자 카운트업

- Slug: `count-up` · Kind: component · Category: `text-motion` (Text motion)
- Summary: A number that counts up and settles.
- Summary (ko): 숫자가 올라가며 멈추기

Count up raises a key figure quickly from zero and slows to a stop at the end. It draws the eye to a big number, while screen readers hear only the final number from the start.

## When to use

- Key numbers whose size you want to stress, such as user counts or revenue.
- The first screen of an introduction page or result summary.
- Three numbers or fewer on one screen.

## When not to use

- Numbers in a table that people must read and compare right away.
- Values that keep changing in real time.
- Small numbers (the difference isn't felt).

## Accessibility

- The moving number is aria-hidden, and only the final number is read via sr-only text.
- With reduced motion, the final number shows at once.
- tabular-nums fixes the digit width so the number doesn't jitter.
- Show the unit (people, cases, %) with the number.

## Alternatives

- [Dashboard Layout](dashboard-layout.md) — Gathering several numbers on one screen without motion.
- [Fade Up](fade-up.md) — Calmly showing numbers together with their descriptions.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/count-up)
