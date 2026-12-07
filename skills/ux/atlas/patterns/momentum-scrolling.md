# Momentum Scrolling · 관성 스크롤

- Slug: `momentum-scrolling` · Kind: component · Category: `gesture` (Gestures)
- Summary: Scrolling that keeps going after release and slows to a stop.
- Summary (ko): 손을 떼도 이어지다 멈추는 스크롤

Momentum scrolling keeps gliding at the release speed after a fast swipe and gradually slows to a stop. Browsers already do this for touch and wheels, so the effect is added only for dragging with a mouse.

## When to use

- People skim a long list quickly, such as a playlist.
- Kiosks or preview screens scrolled by dragging with a mouse.
- It must feel the same as the browser's own scrolling.

## When not to use

- The browser's default scrolling is enough (don't build your own).
- Lists that must stop at exact positions (use scroll snap).
- People who turned on reduced motion.

## Accessibility

- The scroll area has a tabIndex and a name, so it can be scrolled with the keyboard.
- With reduced motion, it doesn't glide after release.
- Touch and wheel use the browser's default behavior.
- overscroll-behavior: contain keeps the page from moving along at the end.

## Alternatives

- [Infinite Scroll](infinite-scroll.md) — Loading more at the end.
- [Scroll Bounce](scroll-bounce.md) — Showing that the end was reached.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/momentum-scrolling)
