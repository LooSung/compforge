# Pixel Typography · 픽셀

- Slug: `pixel-typography` · Kind: concept · Category: `typography-style` (Type styles)
- Summary: Stepped strokes aligned to a pixel grid.
- Summary (ko): 픽셀 격자에 맞춘 계단 모양의 획

Pixel typography builds letters by turning on dots in a small grid, recalling old games and LED signs. This example draws the phrase as a bitmap and scales it up with SVG rectangles.

## When to use

- Games or retro events.
- Staging like an LED sign or clock.
- Short headings.

## When not to use

- Long Korean sentences (the strokes turn to mush).
- Small sizes.
- Notices where readability matters.

## Accessibility

- Letters drawn in SVG are read through role=img and an aria-label (Weekend Market).
- Pixel letters are hard to read small, so use them large.
- Allow the same phrase to appear as text too.
- A toggle to compare with plain text shows the difference the effect makes.

## Alternatives

- [Monospace](monospace.md) — Equal-width cells.
- [Glitch](glitch.md) — A digital error feel.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/pixel-typography)
