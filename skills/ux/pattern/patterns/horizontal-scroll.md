# Horizontal Scroll · 가로 스크롤

- Slug: `horizontal-scroll` · Kind: component · Category: `navigation` (Navigation)
- Summary: Browsing wide content sideways.
- Summary (ko): 넓은 콘텐츠를 좌우로 탐색
- Compare: [Carousel / Horizontal Scroll](../comparisons/carousel-horizontal-scroll.md)

Horizontal scroll lays several cards in a row that people browse sideways: swiped by hand, or moved one screen at a time with previous and next buttons on wide screens.

## When to use

- Preview lists, such as recommended products or recently viewed items.
- Vertical space is tight.
- People don't need to see every item.

## When not to use

- People need to compare every item (use a grid).
- Important content would be cut off and hidden.
- It would advance on its own (the accessibility problems of carousels).

## Accessibility

- The row is a named region that takes focus and scrolls with the arrow keys.
- Previous and next buttons are named and turn off at the ends.
- With scroll-snap, cards stop aligned to their slots.
- Smooth scrolling turns off with reduced motion.

## Alternatives

- [Scrollable Tabs](scrollable-tabs.md) — When tabs overflow.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/horizontal-scroll)
