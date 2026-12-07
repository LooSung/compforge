# Blur · 블러

- Slug: `blur` · Kind: component · Category: `overlay` (Overlays)
- Summary: The screen behind a dialog, out of focus.
- Summary (ko): 창 뒤를 흐리게 처리
- Compare: [Dim / Blur](../comparisons/dim-blur.md)

A blur puts the screen behind a dialog out of focus. It stays light, so colors and layout still say where you were, while the unreadable text keeps attention on the dialog.

## When to use

- Keeping the color and mood of the screen behind.
- Opening a dialog over a screen full of photos.
- Covering personal details behind for a moment.

## When not to use

- Moving large areas on slow devices.
- Placing text straight on the blurred background.
- Sensitive information must be hidden for certain.

## Accessibility

- A light layer goes with the blur, so browsers without it still show the difference.
- The dialog background stays opaque to keep text contrast (WCAG 1.4.3).
- Escape closes it too, and focus returns to the button that opened it.

## Alternatives

- [Dim](dim.md) — Focusing on the dialog by brightness.
- [Glassmorphism](glassmorphism.md) — Styling the dialog itself like glass.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/blur)
