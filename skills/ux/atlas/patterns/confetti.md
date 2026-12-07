# Confetti · 축하 효과

- Slug: `confetti` · Kind: component · Category: `completion` (Completion and rewards)
- Summary: Paper pieces at the moment a goal is reached.
- Summary (ko): 목표 달성 순간의 종이 조각

Confetti bursts once and scatters at the moment a long goal is reached, such as walking for 30 days. It's decoration only, so screen readers skip it, and a message about the achievement appears with it.

## When to use

- Rare moments of reaching a long-held goal.
- Meaningful firsts, such as a first payment or first sale.
- Services with a playful mood.

## When not to use

- Things that happen often (the celebration turns into noise).
- An ordinary save in a work tool.
- Screens with failures or warnings.

## Accessibility

- The effect is aria-hidden, and the achievement is announced with a role=status message.
- With reduced motion, it doesn't burst.
- It plays once and is gone within 1.2 seconds.
- It has pointer-events: none, so it doesn't block buttons underneath.

## Alternatives

- [Success Checkmark](success-checkmark.md) — Quietly reporting success.
- [Achievement Badge](achievement-badge.md) — Recording an achievement.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/confetti)
