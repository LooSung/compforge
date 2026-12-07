# Safe Area · 안전 영역

- Slug: `safe-area` · Kind: component · Category: `layout` (Layout)
- Summary: Padding that avoids the notch and home bar.
- Summary (ko): 노치와 홈 바를 피하는 여백

Safe area padding adds env(safe-area-inset-*) so a phone's notch, rounded corners, and home indicator never cover content.

## When to use

- Mobile web and PWAs that use the full screen.
- There are fixed headers and inputs at the top and bottom.
- The side notch must be avoided in landscape.

## When not to use

- Desktop-only screens.
- Ordinary pages where the browser bar is always visible (they're already safe).
- You'd apply it to every element regardless (only to the edges that need it).

## Accessibility

- The viewport meta needs viewport-fit=cover for the values to be filled in.
- max() sets a minimum padding so it doesn't feel cramped on devices without a notch.
- Pad only the edges that need it to save room for content.
- In landscape, check the left and right padding too.

## Alternatives

- [Sticky Action Bar](sticky-action-bar.md) — A button bar that handles the bottom padding too.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/safe-area)
