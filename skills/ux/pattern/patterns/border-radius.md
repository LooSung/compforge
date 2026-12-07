# Border Radius · 모서리 둥글기

- Slug: `border-radius` · Kind: concept · Category: `foundations` (Design foundations)
- Summary: How far the corners of a box are cut.
- Summary (ko): 상자 모서리를 깎은 정도

Border radius is how far the corners of a box are cut. Square looks firm and round looks soft. A box inside a box needs the outer value minus the padding for the corners to look parallel.

## When to use

- Matching cards, buttons and fields.
- Keeping nested corners parallel.
- Setting the feel of a brand.

## When not to use

- A different value for every element.
- Cutting a small box so far that content is clipped.
- Outer corners of a box touching the screen edge.

## Accessibility

- Round corners do not clip text or the focus ring (WCAG 2.4.7).
- Shape alone does not say pressable; the role does too (WCAG 4.1.2).

## Alternatives

- [Elevation](elevation.md) — Separating by layers.
- [Padding](padding.md) — Adjusting space between corner and content.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/border-radius)
