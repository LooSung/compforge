# Spring · 스프링

- Slug: `spring` · Kind: component · Category: `motion` (Transitions and motion)
- Summary: Overshooting the target, coming back, and settling.
- Summary (ko): 목표를 지나쳤다 돌아와 멈추기

A spring overshoots its target a little, comes back, and settles, like a weight on a spring. It's defined by stiffness and friction instead of duration, so if the target changes mid-motion, it keeps its speed and turns naturally.

## When to use

- A dragged and dropped element returns to its place.
- Elements handled by hand, such as switches or sheets.
- It may be operated again mid-motion.

## When not to use

- Transitions that must finish within a set time.
- Elements showing serious information (errors, payments).
- It bounces so much it's distracting (raise the damping).

## Accessibility

- With reduced motion, it goes straight to the target without bouncing.
- The button text tells the next action (Left, Right).
- The ball is decorative, and the state comes through the button text.
- The animation frame request is canceled, so calculation stops when it leaves the screen.

## Alternatives

- [Ease In / Ease Out](ease-in-out.md) — Moving with a fixed duration and curve.
- [Bounce](bounce.md) — Movement that hits the ground and bounces.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/spring)
