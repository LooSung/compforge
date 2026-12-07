# Achievement Badge · 업적 배지

- Slug: `achievement-badge` · Kind: component · Category: `completion` (Completion and rewards)
- Summary: Locked before earning, the moment of earning, and a shelf of badges.
- Summary (ko): 달성 전 잠금, 획득 순간, 배지 진열

A locked achievement badge shows the remaining progress (4/5) with a ring, and fills with color and shows the date when earned. Locked goals aren't hidden, so people know what to do next.

## When to use

- You give goals to accumulating activity, such as reviews or orders.
- A badge shelf on the profile screen.
- The conditions can be stated as numbers.

## When not to use

- It would encourage meaningless behavior.
- There are only surprise badges with hidden conditions.
- So many badges that the shelf gets cluttered.

## Accessibility

- Progress shows in text, such as 4/5, and locked badges are announced to screen readers.
- Icons and rings are decorative, so they're aria-hidden.
- News of an earned badge is announced with a role=status message.
- Each badge is named with figure and figcaption.

## Alternatives

- [Streak](streak.md) — Habits kept up daily.
- [Confetti](confetti.md) — Celebrating the moment of earning in a big way.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/achievement-badge)
