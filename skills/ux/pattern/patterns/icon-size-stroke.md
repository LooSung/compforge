# Icon Size and Stroke · 아이콘 크기와 선 굵기

- Slug: `icon-size-stroke` · Kind: concept · Category: `foundations` (Design foundations)
- Summary: Draw icons on one grid with one stroke width.
- Summary (ko): 아이콘을 같은 격자와 같은 선 굵기로 맞춘다

The basics of drawing icons on a single grid, such as 24px, with the same stroke width so they read as one set. Mixed sizes and weights make a screen look messy and suggest the wrong icon is more important.

## Origin

Susan Kare showed the approach in 1984 by drawing the Macintosh icons on a grid. Today icon sets with a 24px grid and fixed stroke weights, such as Material Symbols, are common.

## When to use

- Choosing or drawing an icon set.
- Matching sizes when icons sit beside text.
- Mixing icons from several sources.

## When not to use

- Pulling each icon from a different set with a different weight.
- Thin strokes blur at small sizes.

## Accessibility

- Give meaningful icons a name and hide decorative ones with aria-hidden.
- Give icon strokes at least 3:1 contrast against the background (WCAG 1.4.11).

## Alternatives

- [Font Weight](font-weight.md) — Matching icon weight to text weight.
- [Type Scale](type-scale.md) — Matching icon size to text size.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/icon-size-stroke)
