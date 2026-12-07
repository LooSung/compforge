# Masonry Grid · 메이슨리

- Slug: `masonry-grid` · Kind: component · Category: `card-gallery` (Cards and galleries)
- Summary: Cards of different heights stacked like bricks.
- Summary (ko): 높이가 다른 카드를 벽돌처럼

A masonry grid stacks cards of different heights without gaps, like a brick wall. Photos with different proportions aren't cropped, and the number of columns follows the screen width.

## Origin

Named after masonry, where bricks are laid in staggered rows: cards of different heights are stacked without gaps. David DeSandro's JavaScript library Masonry made the name known, and Pinterest is the best-known example.

## When to use

- Collections of ideas or recipes whose photos have different proportions.
- Screens for browsing and picking what you like.
- Card order isn't very important.

## When not to use

- Order matters (the top-to-bottom reading order gets confusing).
- Cards have similar heights (use an ordinary grid).
- Items are compared in aligned rows, like a table.

## Accessibility

- CSS columns flow top to bottom within each column, so place the DOM in reading order.
- Name the list so the number of items is read along with it.
- Use break-inside: avoid so cards aren't split between columns.
- Column count buttons announce their state with aria-pressed.

## Alternatives

- [Card](card.md) — Same-size cards in aligned rows.
- [Image Gallery](image-gallery.md) — Looking closely at photos one by one.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/masonry-grid)
