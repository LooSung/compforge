# No Filter Results · 필터 결과 없음

- Slug: `no-filter-results` · Kind: component · Category: `empty-error` (Empty states and errors)
- Summary: An empty result that shows the filters in use and suggests loosening them.
- Summary (ko): 적용한 필터를 보여 주고 완화를 제안하는 빈 결과

When too many filters leave no results, this shows the filters in use and lets people remove them one by one or clear them all in place, so they can fix whichever condition emptied the list.

## When to use

- Lists where several filters stack, such as places to stay, products, or jobs.
- The filter panel is collapsed, so the applied conditions are hard to see.
- Removing just one condition would likely bring results.

## When not to use

- The query caused the empty result (use no results).
- There's no data even without filters (use an empty state).
- There's only one filter (a clear button is enough).

## Accessibility

- Filter chips are buttons whose names say what pressing does, such as "Remove pool filter".
- The × symbol is aria-hidden, and the action is stated in words.
- Make the results area aria-live="polite" so the result of removing a filter is read out.
- Clear all filters returns to the starting state in one step.

## Alternatives

- [No Results](no-results.md) — The query is the cause.
- [Empty State](empty-state.md) — There's no data at all.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/no-filter-results)
