# Swipe Navigation · 스와이프 이동

- Slug: `swipe-navigation` · Kind: component · Category: `gesture` (Gestures)
- Summary: Swiping sideways to the next screen.
- Summary (ko): 옆으로 밀어 다음 화면으로

Swipe navigation moves between screens of the same kind by swiping sideways. CSS scroll snap stops exactly one screen at a time, and the current screen's title and previous and next buttons sit on top.

## When to use

- People view same-format screens in turn, such as weather by day or photos.
- There are few screens and they have an order.
- People flick through with one hand on mobile.

## When not to use

- Moving between screens of different kinds (use tabs or a bottom tab bar).
- Other elements on the screen also slide sideways.
- There are so many screens that reaching the right one takes long.

## Accessibility

- Previous and next buttons do the same moves.
- The current screen's title changes with aria-live to announce the position.
- Screens out of view are inert, so Tab doesn't wander into them.
- scroll-snap is a browser feature, so keyboard scrolling also stops screen by screen.

## Alternatives

- [Tabs](tabs.md) — Moving between screens of different kinds.
- [Carousel](carousel.md) — Flicking through several cards in a row.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/swipe-navigation)
