# Virtualized List · 가상 스크롤

- Slug: `virtualized-list` · Kind: component · Category: `list-table` (Lists and tables)
- Summary: Drawing thousands of items lightly.
- Summary (ko): 수천 개 항목을 가볍게 그리기

A virtualized list draws only the few rows visible on screen out of thousands, so even very long lists stay fast. The full height is kept, so the scrollbar shows the real position.

## When to use

- Lists with thousands of rows or more, such as logs or order history.
- All rows have the same height.
- Scrolling performance is a problem.

## When not to use

- There are a few hundred rows or fewer (just rendering them is simpler).
- People need find in page (Ctrl+F) to search the content.
- Row heights vary (it gets complicated, since heights must be measured).

## Accessibility

- Many rows aren't in the DOM, so each row announces its position in the whole with aria-setsize and aria-posinset.
- The scroll area is a named region that takes focus and scrolls with the keyboard.
- A few extra rows are drawn above and below so fast scrolling shows fewer blank rows.
- The browser's find can't reach off-screen rows, so provide a search feature too.

## Alternatives

- [Load More](load-more.md) — Loading only as much as needed.
- [Pagination](pagination.md) — Splitting into pages.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/virtualized-list)
