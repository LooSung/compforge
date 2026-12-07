# Tap · 탭 제스처

- Slug: `tap` · Kind: component · Category: `gesture` (Gestures)
- Summary: Pressing once to open or choose.
- Summary (ko): 한 번 눌러 열거나 고르기

A tap, pressing once, is the most basic gesture. Even when the visible icon is small, the touch area is at least 44×44px, and the background changes the moment it's pressed so people know it registered.

## When to use

- Small icon-only buttons, such as close or more.
- Pressing a whole list row opens it.
- Every screen used with fingers.

## When not to use

- Touch areas are so dense they overlap (make room first).
- A single press would cause an irreversible result (add a confirmation step).
- Actions visible only on mouse hover.

## Accessibility

- Touch areas are at least 44×44px, beyond WCAG 2.5.8 (24px) and platform guidelines.
- Icon-only buttons get a name with aria-label.
- touch-manipulation removes the delay after a tap.
- The pressed state shows immediately with color.

## Alternatives

- [Icon Button](icon-button.md) — The name and look of icon-only buttons.
- [Long Press](long-press.md) — Keeping extra actions separate.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/tap)
