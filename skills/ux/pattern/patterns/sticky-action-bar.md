# Sticky Action Bar · 하단 고정 버튼

- Slug: `sticky-action-bar` · Kind: component · Category: `layout` (Layout)
- Summary: A main button that's always visible on mobile.
- Summary (ko): 모바일에서 늘 보이는 주요 버튼
- Compare: [Floating Action Button / Sticky Action Bar](../comparisons/floating-action-button-sticky-action-bar.md)

A sticky action bar keeps the price and the buy button at the bottom of the screen while people read the product details. It sits within thumb reach, so they can act right away.

## When to use

- There's one action at the end of a long description, as for a product or booking.
- Mobile screens.
- A summary such as the price shows alongside.

## When not to use

- There are several actions.
- The keyboard comes up during form input (hide it so it doesn't cover anything).
- Wide desktop screens (use a summary box beside the content).

## Accessibility

- Add safe-area-inset-bottom padding to clear the home indicator.
- Leave padding of the same height at the end of the page so the last content isn't covered.
- Change the button's result into words ("Added").
- The bar comes after the content in document order, so the reading order is natural.

## Alternatives

- [FAB](fab.md) — The main action on a list screen.
- [Sticky Header](sticky-header.md) — Fixing things at the top.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/sticky-action-bar)
