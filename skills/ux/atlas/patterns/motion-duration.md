# Motion Duration · 모션 지속 시간

- Slug: `motion-duration` · Kind: concept · Category: `foundations` (Design foundations)
- Summary: Set animation length by how far and how much things move.
- Summary (ko): 움직이는 거리와 크기에 맞춰 애니메이션 길이를 정한다

The basics of deciding how many milliseconds an animation runs. Keeping small changes such as a colour shift short and big transitions across the screen a little longer feels fast while letting people follow what changed.

## Origin

Jakob Nielsen noted in Usability Engineering (1993) that responses within 0.1 seconds feel instant. Design systems build on this, setting about 100ms for small changes and about 300ms for big transitions.

## When to use

- Setting animation length for buttons, menus and screen transitions.
- Creating motion tokens for a design system.
- Getting feedback that screens feel sluggish.

## When not to use

- Using the same length for every movement.
- Hiding loading behind a long animation.

## Accessibility

- Reduce motion with prefers-reduced-motion for people who ask for less.
- Let people pause anything that moves for more than five seconds (WCAG 2.2.2).

## Alternatives

- [Doherty Threshold](doherty-threshold.md) — Keeping responses within 400ms.
- [Interaction States](interaction-states.md) — Defining the look at the moment a state changes.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/motion-duration)
