# Search Scope Tabs · 검색 범위 탭

- Slug: `search-scope-tabs` · Kind: component · Category: `search-discovery` (Search and discovery)
- Summary: Switching the search scope between all, products, and brands.
- Summary (ko): 전체·상품·브랜드로 검색 범위 전환

Search scope tabs change where the same query looks. Each tab shows its result count so people know where results are, and the query stays the same when they switch.

## When to use

- Results come in different kinds, such as products, brands, or posts.
- Each kind looks different and is hard to mix.
- Narrowing the scope of a unified search.

## When not to use

- Applying conditions within one kind (use search filters).
- There are six or more scopes.
- There are few results and one list is enough.

## Accessibility

- Use the tablist, tab, and tabpanel roles with aria-selected and aria-controls.
- Moving tabs with ←/→, Home, and End changes the results at once.
- Only the selected tab is in the Tab order, so the tab list is passed in one step.
- Tab names include the result count, read along with them.

## Alternatives

- [Tabs](tabs.md) — Switching content groups unrelated to search.
- [Segmented Control](segmented-control.md) — Only changing how results are shown.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/search-scope-tabs)
