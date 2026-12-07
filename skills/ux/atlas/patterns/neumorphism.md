# Neumorphism · 뉴모피즘

- Slug: `neumorphism` · Kind: concept · Category: `design-style` (Design styles)
- Summary: Soft surfaces that bulge out or sink in.
- Summary (ko): 튀어나오고 들어간 부드러운 면

Neumorphism gives a surface the same color as the background both a light and a dark shadow, so it seems to bulge softly or press in. A pressed button switches to an inner shadow and looks sunken.

## Origin

A blend of "new" and "skeuomorphism". It's credited with starting to spread in design communities in late 2019.

## When to use

- Screens with few controls, such as widgets or a remote control.
- You want to express the feel of pressing and releasing.
- Visual experiments or portfolios.

## When not to use

- Ordinary services where buttons must stand apart from the background (contrast is low).
- Forms with many states.
- Services with many low-vision users.

## Accessibility

- Contrast between surface and background is low, making button edges hard to find; raise the contrast of icons and text.
- Don't show the pressed state with shadow alone; use aria-pressed and words too.
- Show the focus ring clearly.
- Announce a switch's on state through its position and role=switch.

## Alternatives

- [Claymorphism](claymorphism.md) — Colored, clay-like volume.
- [Material Design](material-design.md) — Showing hierarchy with shadows.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/neumorphism)
