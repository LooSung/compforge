# Pagination · 페이지네이션

- Slug: `pagination` · Kind: component · Category: `navigation` (Navigation)
- Summary: Numbered buttons that split a long list into pages.
- Summary (ko): 긴 목록을 페이지 단위로 나누어 이동하는 번호 버튼
- Compare: [Pagination / Infinite Scroll](../comparisons/pagination-infinite-scroll.md)

Pagination splits many results into pages of a fixed size, moved through with page numbers and previous and next buttons. People can remember a position and find it again.

## When to use

- People need to remember a position in a list and come back to it, such as search results or order history.
- People should know the total amount.
- People need to reach the footer or content below the list.

## When not to use

- Content is browsed without breaks, like a feed (consider infinite scroll).
- There are only one or two pages of items.
- People would have to press small number buttons repeatedly on mobile (consider a load more button).

## Accessibility

- Wrap it in &lt;nav aria-label> so it's announced as page navigation.
- Set aria-current="page" on the current page button.
- Give icon-only previous and next buttons an aria-label, and disable them at the ends.
- Hide the ellipsis (…) with aria-hidden to avoid needless reading.

## Alternatives

- [Load More](load-more.md) — Continuing on mobile.
- [Infinite Scroll](infinite-scroll.md) — Exploratory feeds.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/pagination)
