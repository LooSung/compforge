# Responsive Grid · 반응형 그리드

- Slug: `responsive-grid` · Kind: component · Category: `layout` (Layout)
- Summary: A grid whose column count changes with the width.
- Summary (ko): 폭에 따라 열 수가 바뀌는 격자

A responsive grid only sets the minimum width of a cell and creates as many columns as fit. Without breakpoints, cells fill evenly at any width.

## When to use

- Same-size items repeat, such as products, photos, or cards.
- Screen widths vary.
- You don't want to manage breakpoints separately.

## When not to use

- Items must differ in size (use a bento grid or masonry).
- The column count is fixed by design.
- Rows and columns are compared, like a table.

## Accessibility

- The DOM order is the visual order, so the reading order never drifts.
- Name the list so the number of items is read along with it.
- Zooming only reduces the columns; content isn't cut off (WCAG 1.4.10).
- It uses only repeat(auto-fill, minmax()) and needs no JavaScript.

## Alternatives

- [Card Grid](card-grid.md) — Aligning rows inside cards.
- [Masonry Grid](masonry-grid.md) — Items of different heights.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/responsive-grid)
