# Search Filters · 검색 결과 필터

- Slug: `search-filters` · Kind: component · Category: `search-discovery` (Search and discovery)
- Summary: Narrowing results with conditions and summing up the ones applied.
- Summary (ko): 조건으로 결과를 좁히고 적용한 조건을 요약
- Compare: [Filter / Sort](../comparisons/filter-sort.md)

Search filters narrow results by conditions such as price and color. The result count updates as soon as something is chosen, and applied conditions gather as chips above the results to remove one by one or all at once.

## When to use

- There are many results to narrow by conditions.
- There are fixed attributes such as price, size, or color.
- Several conditions apply together.

## When not to use

- There are only a few results.
- There's one condition and tabs or sorting are enough (use search scope tabs).
- There are dozens of conditions that need their own screen.

## Accessibility

- Condition groups are named with fieldset and legend.
- Conditions are checkboxes, toggled with Space.
- The changed result count is read via aria-live.
- Summary chip names say what they remove, such as "Remove white filter".

## Alternatives

- [Filter Chip](filter-chip.md) — Choosing a few conditions in one row.
- [No Filter Results](no-filter-results.md) — Conditions leave zero results.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/search-filters)
