# Shiny Text · 샤이니 텍스트

- Slug: `shiny-text` · Kind: component · Category: `text-motion` (Text motion)
- Summary: A band of light passing over the letters.
- Summary (ko): 글자 위로 빛이 스치고 지나감

Shiny text sends a slanted band of light across the letters so they seem to glint. The band is a gradient clipped to the letters, so the text can still be selected and copied.

## When to use

- A short heading that should catch the eye once, such as a sale or a new feature.
- Short text on a button or badge.
- Decoration that can stop after two or three glints.

## When not to use

- Body text people read at length.
- Several on one screen at once.
- Showing that something is loading (use a skeleton).

## Accessibility

- Letters keep their contrast outside the passing band.
- The number of sweeps is limited so it ends within five seconds (WCAG 2.2.2).
- With reduced motion, the plain colour stays.

## Alternatives

- [Gradient Typography](gradient-typography.md) — Colours flowing without movement.
- [Animated Highlight](animated-highlight.md) — Emphasizing one word.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/shiny-text)
