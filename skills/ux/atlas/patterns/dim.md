# Dim · 딤

- Slug: `dim` · Kind: component · Category: `overlay` (Overlays)
- Summary: A dark layer behind a dialog.
- Summary (ko): 창 뒤를 어둡게 덮는 막
- Compare: [Dim / Blur](../comparisons/dim-blur.md)

A dim covers the screen behind a dialog with a see-through black layer. The change in brightness says only the dialog can be answered now, and pressing the layer closes it.

## When to use

- A dialog waiting for an answer opens.
- The screen behind cannot be used for a moment.
- The edge of the dialog is hard to tell from the background.

## When not to use

- People need to see the screen behind while working.
- Opening a small menu or tooltip.
- The whole screen is loading (use a loading overlay).

## Accessibility

- It opens with showModal on a dialog, so focus cannot reach the screen behind.
- Escape closes it too, and focus returns to the button that opened it.
- There is a close button besides pressing the layer.

## Alternatives

- [Blur](blur.md) — Keeping the color and mood of the screen behind.
- [Modal Dialog](modal-dialog.md) — Designing the content and buttons of the dialog.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/dim)
