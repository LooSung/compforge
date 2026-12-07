# No Results · 검색 결과 없음

- Slug: `no-results` · Kind: component · Category: `empty-error` (Empty states and errors)
- Summary: An empty result that helps people change their query.
- Summary (ko): 조건을 바꾸도록 돕는 빈 결과

When a search finds nothing, no results shows what was searched and suggests similar terms and fixes, so people search again instead of leaving a blank screen.

## When to use

- Lists, products, or documents searched by keyword.
- People search for proper nouns or loanwords that are often misspelled.
- Similar results can be suggested.

## When not to use

- Filters caused the empty result (use no filter results).
- The screen has no data from the start (use an empty state).
- A search server error (use an error state).

## Accessibility

- Make the results area aria-live="polite" so the lack of results is read out.
- Put the query in the title as typed so people can check what they searched.
- Suggested queries are buttons that search again right away.
- Clearing the query returns to the original list.

## Alternatives

- [Empty State](empty-state.md) — A first screen where nothing has been created yet.
- [No Filter Results](no-filter-results.md) — The filter conditions are too narrow.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/no-results)
