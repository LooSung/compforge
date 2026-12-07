# Interaction States · 상호작용 상태

- Slug: `interaction-states` · Kind: concept · Category: `foundations` (Design foundations)
- Summary: Give default, hover, pressed and disabled their own look.
- Summary (ko): 기본, 올렸을 때, 누를 때, 비활성마다 다른 모양을 준다

The basics of making a pressable or selectable element look different by default, on hover, while pressed and when unavailable. Telling states apart shows at once whether something was pressed and whether it can be.

## Origin

When CSS2 defined pseudo-classes such as :hover, :active and :focus in 1998, giving each state its own look became standard on the web. Design systems keep each state's colour change as a token.

## When to use

- Making pressable or selectable elements such as buttons, links and fields.
- Defining component states in a design system.
- Showing when something is briefly unavailable, such as loading or disabled.

## When not to use

- Fading a disabled element so much it can't be read.
- Showing information only on hover so touch screens can't see it.

## Accessibility

- Announce disabled with disabled or aria-disabled, and give the reason if there is one.
- Show state differences through shape or text, not colour alone (WCAG 1.4.1).

## Alternatives

- [Focus Indicator](focus-indicator.md) — Showing where keyboard focus is.
- [Color Contrast](color-contrast.md) — Matching contrast across state colours.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/interaction-states)
