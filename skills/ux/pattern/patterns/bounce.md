# Bounce · 바운스

- Slug: `bounce` · Kind: component · Category: `motion` (Transitions and motion)
- Summary: Hitting the ground and bouncing back up.
- Summary (ko): 바닥에 닿아 튀어 오르는 움직임

A bounce moves like a ball dropped on the floor, bouncing lower each time until it stops. When a product goes into the cart, the cart hops once and draws the eye to where the number changed.

## When to use

- You show where the result of an action elsewhere landed.
- Icons whose number went up, such as a cart or notifications.
- Services with a light, playful mood.

## When not to use

- Errors or warnings (use a shake or a message).
- Attention-grabbing that keeps repeating.
- The reaction of the pressed button itself (use a micro-interaction).

## Accessibility

- The new count is announced with role=status, so people who miss the motion still know.
- With reduced motion, it doesn't bounce.
- It plays once and never repeats on its own.
- The bounce height is kept small at 14px.

## Alternatives

- [Spring](spring.md) — Movement that overshoots the target and comes back.
- [Badge](badge.md) — When the number changing is enough.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/bounce)
