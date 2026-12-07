# Elevation · 그림자 단계

- Slug: `elevation` · Kind: concept · Category: `foundations` (Design foundations)
- Summary: Showing height above the page with shadow.
- Summary (ko): 떠 있는 높이를 그림자로 표시

Elevation shows how high a box floats above the page with a shadow. Without one a menu blends into what is behind; too dark and only the shadow is seen. Higher layers get wider, softer shadows.

## When to use

- Screens on top, like menus and dialogs.
- A card being dragged.
- A header that stays above content while scrolling.

## When not to use

- Every card resting on the page.
- Marking a selection with shadow alone.
- Dark backgrounds where shadows do not show.

## Accessibility

- High contrast mode drops shadows, so keep a border too (WCAG 1.4.11).
- A floating screen moves focus and has a name apart from its shadow (WCAG 4.1.2).

## Alternatives

- [Material Design](material-design.md) — A design with set height levels.
- [Border Radius](border-radius.md) — Separating by shape.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/elevation)
