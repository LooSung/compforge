# Slide · 슬라이드

- Slug: `slide` · Kind: component · Category: `motion` (Transitions and motion)
- Summary: Sliding in from one edge.
- Summary (ko): 한쪽 가장자리에서 밀려 들어오기

A slide brings an element in from one edge and takes it out the same way. Because it comes and goes in the same direction, people know where it's tucked away.

## When to use

- Notices rising from the bottom or panels coming from the side.
- Where it appears is tied to an edge of the screen.
- Closing hides it back in that direction.

## When not to use

- Small elements in the middle of the screen (use a fade).
- It would enter and leave in different directions.
- Moving slowly over a long distance.

## Accessibility

- The hide button announces the shown state with aria-pressed.
- While disappearing, it's marked aria-hidden.
- With reduced motion, it's added and removed without moving.
- The card sits against its entering edge so no part of it shows from the start.

## Alternatives

- [Fade](fade.md) — Appearing in place.
- [Drawer](drawer.md) — The full pattern for a menu coming from the side.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/slide)
