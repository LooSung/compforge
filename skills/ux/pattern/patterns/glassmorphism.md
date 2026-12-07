# Glassmorphism · 글래스모피즘

- Slug: `glassmorphism` · Kind: concept · Category: `design-style` (Design styles)
- Summary: A blurred glass texture.
- Summary (ko): 흐린 유리 질감

Glassmorphism makes a translucent surface look like frosted glass by blurring the background behind it. backdrop-filter blurs what's behind, and a thin white border draws the edge of the glass.

## Origin

A blend of glass and "-morphism". The name is credited to the designer Michał Malewicz around 2020.

## When to use

- Cards or menus floating over a colorful background.
- Overlapping while showing a hint of the context behind.
- Landing pages or widgets where atmosphere matters.

## When not to use

- The background is too plain for the glass effect to show.
- Text-heavy screens (contrast shifts with the background).
- Services used on many low-end devices (blur is costly).

## Accessibility

- Check text contrast at the brightest part of the background so it holds when the background changes.
- For people with prefers-reduced-transparency, an opaque surface is recommended.
- A border shows the card's edge.
- States are also announced in words.

## Alternatives

- [Liquid Glass](liquid-glass.md) — Glass with reflections and refraction added.
- [Flat Design](flat-design.md) — Planes with constant contrast regardless of background.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/glassmorphism)
