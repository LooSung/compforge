# Outline · 아웃라인

- Slug: `outline` · Kind: concept · Category: `typography-style` (Type styles)
- Summary: Shapes defined by letter outlines rather than fill.
- Summary (ko): 내부보다 글자 외곽선으로 형태를 강조

Outline type leaves the inside of letters empty and draws only the outline to show their shape. It's made with -webkit-text-stroke on bold letters and mixed with filled letters for contrast.

## When to use

- Adding contrast within a large heading.
- Laying text lightly over a photo.
- Pairing with filled letters.

## When not to use

- Small sizes (the lines are too thin to read).
- Body text.
- Over busy backgrounds.

## Accessibility

- Check that large styled text still contrasts with its background.
- Screen readers should hear the same phrase as is, not the decorated letters.
- The phrase keeps its meaning even with the decorative effect removed.
- A toggle to compare with plain text shows the difference the effect makes.

## Alternatives

- [Gradient Typography](gradient-typography.md) — Filling the inside with color.
- [Neon Sign](neon-sign.md) — A glowing outline.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/outline)
