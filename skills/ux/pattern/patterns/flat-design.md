# Flat Design · 플랫

- Slug: `flat-design` · Kind: concept · Category: `design-style` (Design styles)
- Summary: Planes and color, without shadows.
- Summary (ko): 그림자 없이 면과 색으로

Flat design drops shadows, textures, and depth effects and builds the screen from solid planes and clear color contrast. It spread on mobile screens in the early 2010s; every design style entry draws the same playlist card so the differences can be compared.

## Origin

It means drawing things flat, without depth. It spread widely through Microsoft's Metro design for Windows Phone in 2010 and Apple's iOS 7 in 2013.

## When to use

- Simple screens read quickly on small displays.
- Icons and color can carry the information hierarchy.
- It must look the same across many devices.

## When not to use

- You'd flatten things until pressable and non-pressable can't be told apart.
- Layered screens that must show hierarchy through depth.
- You'd rely on color alone to tell states apart.

## Accessibility

- Give buttons enough contrast that a colored plane alone looks pressable.
- State changes show with both color and words (Play, Pause).
- Switches announce their on state with role=switch.
- Show a separate focus ring.

## Alternatives

- [Material Design](material-design.md) — Adding hierarchy with shadows.
- [Minimalism](minimalism.md) — Reducing the elements themselves.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/flat-design)
