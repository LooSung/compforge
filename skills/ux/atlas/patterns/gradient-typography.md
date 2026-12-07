# Gradient Typography · 그라데이션

- Slug: `gradient-typography` · Kind: concept · Category: `typography-style` (Type styles)
- Summary: Color or brightness that shifts gradually within the letters.
- Summary (ko): 글자 안에서 색이나 밝기가 점진적으로 변화

Gradient typography fills letters with a gradient of several colors. It's made with background-clip: text, which cuts the background to the shape of the letters.

## When to use

- Large headings on landing pages.
- Bright, modern brands.
- Emphasizing one or two words.

## When not to use

- The light part of the gradient has low contrast with the background.
- Body text.
- Repeating it on every heading.

## Accessibility

- Check that large styled text still contrasts with its background.
- Screen readers should hear the same phrase as is, not the decorated letters.
- The phrase keeps its meaning even with the decorative effect removed.
- A toggle to compare with plain text shows the difference the effect makes.

## Alternatives

- [Y2K Chrome](chrome-typography.md) — Metallic gradients.
- [Outline](outline.md) — Leaving the inside empty.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/gradient-typography)
