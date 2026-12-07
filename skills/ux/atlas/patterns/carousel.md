# Carousel · 캐러셀

- Slug: `carousel` · Kind: component · Category: `card-gallery` (Cards and galleries)
- Summary: A set of cards that slide sideways.
- Summary (ko): 옆으로 넘기는 카드 묶음
- Compare: [Carousel / Horizontal Scroll](../comparisons/carousel-horizontal-scroll.md)

A carousel shows banners or photos one at a time and moves through them with previous and next buttons and dots. When it advances on its own, it pauses on hover or focus and has a pause button.

## Origin

Named after the merry-go-round (carousel): items rotate and come to the front in turn.

## When to use

- Content that takes turns in one spot, such as event banners.
- You show a few photos one after another.
- Space is tight and only one item can show at a time.

## When not to use

- Information people must see (later slides are rarely seen).
- Several items are compared (use horizontal scroll or a grid).
- There are very many slides.

## Accessibility

- Follow the WAI-ARIA carousel with aria-roledescription and slide names such as "1 of 3, Winter sale".
- Auto-advance has a pause button and stops during hover and focus (WCAG 2.2.2).
- With reduced motion, it doesn't advance on its own.
- Only the current slide stays in the accessibility tree, and the dot buttons announce the position with aria-current.

## Alternatives

- [Horizontal Scroll](horizontal-scroll.md) — Showing several at once.
- [Image Gallery](image-gallery.md) — Choosing a photo to view large.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/carousel)
