# Zoom Controls · 확대·축소 버튼

- Slug: `zoom-controls` · Kind: component · Category: `button` (Buttons and states)
- Summary: Making what is in view bigger, step by step.
- Summary (ko): 지금 보는 것을 단계별로 크게 보기
- Compare: [Search / Zoom In](../comparisons/search-zoom-in.md)

Zoom controls put zoom in, zoom out and the current scale beside a map or picture. People who find pinching hard can zoom one step at a time, and the buttons stop at the ends.

## When to use

- Things seen up close, like maps, plans and photos.
- Zooming with a mouse or keyboard.
- Knowing the current scale.

## When not to use

- Finding something else (use a search field).
- Bigger text is enough.
- There is nothing more to see.

## Accessibility

- Buttons alone zoom, with no two-finger gesture (WCAG 2.5.1).
- The scale is announced with role="status".
- The zoomed area scrolls with the keyboard too (WCAG 2.1.1).

## Alternatives

- [Pinch to Zoom](pinch-to-zoom.md) — Zooming with two fingers.
- [Image Magnifier](image-magnifier.md) — Seeing only a part up close.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/zoom-controls)
