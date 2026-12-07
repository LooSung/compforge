# Cursor Trail · 커서 트레일

- Slug: `cursor-trail` · Kind: component · Category: `cursor` (Cursor effects)
- Summary: A tail of dots that follows the pointer.
- Summary (ko): 포인터를 따라오는 점 꼬리

A cursor trail draws a tail of dots behind the pointer. Each dot eases toward the one ahead, so the tail bends smoothly and gathers when the pointer stops.

## When to use

- Light screens such as holidays and events.
- Introductions with wide empty areas.
- Adding mood without function.

## When not to use

- Screens for reading or typing.
- Editing tools where the exact pointer position matters.
- Audiences with many slow devices.

## Accessibility

- The tail is aria-hidden decoration and never blocks clicks.
- The calculation stops when the tail catches up.
- Nothing is drawn on touch screens or with reduced motion.

## Alternatives

- [Image Trail](image-trail.md) — Leaving photos instead of dots.
- [Blend Mode Cursor](blend-cursor.md) — Emphasizing with a single circle.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/cursor-trail)
