# Infinite Scroll · 무한 스크롤

- Slug: `infinite-scroll` · Kind: component · Category: `navigation` (Navigation)
- Summary: Loading more when the end is reached.
- Summary (ko): 끝에 닿으면 이어서 불러오기
- Compare: [Pagination / Infinite Scroll](../comparisons/pagination-infinite-scroll.md)

Infinite scroll loads and appends the next batch automatically as people near the end of a list. In feeds made for browsing, it removes the work of turning pages.

## Origin

Exactly what it says: loading on and on, without end. It's credited to Aza Raskin, who devised it in 2006.

## When to use

- Content that's browsed continuously, such as social feeds or photos.
- Lists where discovery matters more than order.
- Page buttons are a hassle on mobile.

## When not to use

- People need to find specific items again (use pagination).
- There's a footer below the list people must see (use a load more button).
- Search results where sorting and comparing matter.

## Accessibility

- Announce loading and the last item with role="status".
- Keep a Load more button that does the same, for keyboard users and for when automatic detection fails.
- The scroll area is a named region, so it can be scrolled with the keyboard.
- If the first batch doesn't fill the area, load the next one right away.

## Alternatives

- [Load More](load-more.md) — Loading only when people ask for it.
- [Pagination](pagination.md) — When people need to remember a position.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/infinite-scroll)
