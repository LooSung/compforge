# Z-pattern · Z 패턴

- Slug: `z-pattern` · Kind: component · Category: `layout` (Layout)
- Summary: Placing information so the eye moves side to side on a simple screen.
- Summary (ko): 단순한 화면에서 시선이 좌우로 이어지도록 정보 배치

A Z-pattern places elements along the Z-shaped path the eye follows on a sparse screen: top left, top right, bottom left, bottom right. The main action goes at the end of the path.

## When to use

- Screens with few elements, such as the first screen of a landing page.
- You want the eye to end on the main action.
- Ads and banners.

## When not to use

- Text-heavy screens (they're read in an F pattern).
- Lists and tables.
- So many elements that the path blurs.

## Accessibility

- Keep the DOM in the same order as the Z path so the reading and visual order match.
- The eye path marks are decorative, so they're aria-hidden.
- The main action is a real button and comes last.
- Use only grid placement, avoiding absolute positioning, so nothing overlaps when zoomed.

## Alternatives

- [F-pattern](f-pattern.md) — F-shaped scanning flow for text-heavy screens.
- [Hero Section](hero-section.md) — A first screen built around a title and an action.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/z-pattern)
