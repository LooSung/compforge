# Card Grid · 카드 그리드

- Slug: `card-grid` · Kind: component · Category: `layout` (Layout)
- Summary: Repeating cards in an even grid.
- Summary (ko): 반복되는 카드를 일정한 격자로 배치

A card grid places cards of the same shape in an even grid and aligns each card's content vertically so the button rows line up even when titles differ in length.

## When to use

- The same structure repeats, as with products, plans, or articles.
- Buttons at the bottom of cards should line up.
- The column count changes with the width.

## When not to use

- Card heights differ a lot (use masonry).
- There are many values to compare (use a table).
- There are only one or two cards.

## Accessibility

- The card list is a named ul, so the number of items is read along with it.
- Lay cards out as vertical flex and give the button mt-auto so the rows line up.
- The column count follows the container width, and the DOM order is kept.
- When buttons share a name, add the product with aria-label.

## Alternatives

- [Responsive Grid](responsive-grid.md) — Simple cell layout.
- [Card](card.md) — How a single card is built.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/card-grid)
