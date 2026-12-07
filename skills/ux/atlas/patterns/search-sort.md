# Search Sort · 검색 결과 정렬

- Slug: `search-sort` · Kind: component · Category: `search-discovery` (Search and discovery)
- Summary: Reordering results by relevance or price.
- Summary (ko): 추천순·가격순으로 결과 순서 바꾸기
- Compare: [Filter / Sort](../comparisons/filter-sort.md)

Search sort is a menu button that changes the order of search results. The button shows the current order, and the menu lists the choices with a check on the current one. Choosing one closes the menu and re-sorts the list.

## When to use

- There are criteria to compare, such as price or review count.
- Results run past one screen.
- The default order, such as recommended, has an unclear basis.

## When not to use

- Results need narrowing (use search filters).
- People must set the order themselves (use a sortable list).
- There are only two criteria and a toggle is enough.

## Accessibility

- The button announces the menu with aria-haspopup="menu" and aria-expanded.
- Items are menuitemradio, with aria-checked on the current order.
- Opening it focuses the current order; ↑/↓ move, and Esc returns to the button.

## Alternatives

- [Search Filters](search-filters.md) — Reducing the number of results rather than their order.
- [Sortable List](sortable-list.md) — People set the order themselves.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/search-sort)
