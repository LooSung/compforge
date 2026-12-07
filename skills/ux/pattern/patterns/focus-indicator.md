# Focus Indicator · 포커스 표시

- Slug: `focus-indicator` · Kind: concept · Category: `foundations` (Design foundations)
- Summary: An outline that shows where keyboard focus is now.
- Summary (ko): 키보드로 지금 어디에 있는지 보여 주는 테두리

The mark around the element currently chosen while moving with a keyboard. Removing the default outline without a replacement leaves keyboard users unable to tell where they are.

## Origin

WCAG 2.0 (2008) set the bar with 2.4.7 Focus Visible, and WCAG 2.2 (2023) added 2.4.11 Focus Not Obscured and 2.4.13 Focus Appearance.

## When to use

- Using styles that remove or change the outline.
- Defining focus styles in a design system.
- Building screens where focus moves around, such as modals and menus.

## When not to use

- Just removing the outline because it bothers people on click.
- Using a colour so close to the background that it's hard to see.

## Accessibility

- Make focus indicators at least 2px thick with at least 3:1 contrast against their surroundings (WCAG 2.4.13).
- Use :focus-visible to separate mouse clicks, but keep the keyboard indicator.

## Alternatives

- [Interaction States](interaction-states.md) — Defining hover and pressed looks together.
- [Color Contrast](color-contrast.md) — Matching the contrast of the indicator colour.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/focus-indicator)
