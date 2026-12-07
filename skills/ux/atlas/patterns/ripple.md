# Ripple · 리플

- Slug: `ripple` · Kind: component · Category: `cursor` (Cursor effects)
- Summary: A wave that spreads from the point of the press.
- Summary (ko): 누른 자리에서 물결이 퍼짐

A ripple spreads a faint circle from the point that was pressed to show the press landed. It starts at the pointer or finger, or in the middle for a keyboard press.

## When to use

- Buttons that need an instant reaction.
- Touch screens.
- When the result appears later without a page change.

## When not to use

- Things that cannot be pressed.
- Reporting the result by the wave alone (status text is needed).
- Small cells in a dense table.

## Accessibility

- Enter and Space make a ripple too.
- The pressed colour changes too, so the wave is not the only sign.
- With reduced motion, the wave is hidden.

## Alternatives

- [Tap](tap.md) — Changing only the colour on press.
- [Micro-interaction](micro-interaction.md) — Showing a state change after the press.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/ripple)
