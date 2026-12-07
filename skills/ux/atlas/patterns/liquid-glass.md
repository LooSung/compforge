# Liquid Glass · 리퀴드 글래스

- Slug: `liquid-glass` · Kind: concept · Category: `design-style` (Design styles)
- Summary: A glass surface that light and color shine and bend through.
- Summary (ko): 빛과 색이 비치고 굴절되는 유리 표면

Liquid glass is a style in which the light and color of the background show through a clear glass surface and light seems to reflect at its edges. This example approximates it with a saturated blur, a top reflection, and inner highlights; true refraction depends on platform features.

## Origin

The name of the design language Apple introduced across its operating systems, including iOS 26, in 2025.

## When to use

- Control bars floating over photos or video.
- Layering controls without covering the content.
- Matching the look of the latest platforms.

## When not to use

- Long text over bright, busy backgrounds.
- Overusing heavy filters to imitate refraction on the web.
- Screens where contrast can't be guaranteed.

## Accessibility

- Check text shadow and contrast together so text stays readable when the background changes.
- With prefers-reduced-transparency, switching to opaque surfaces is recommended.
- The reflection layer is pointer-events: none decoration.
- States are announced in words.

## Alternatives

- [Glassmorphism](glassmorphism.md) — Simple frosted glass.
- [Material Design](material-design.md) — Opaque surfaces and shadows.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/liquid-glass)
