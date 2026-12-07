# Recent Searches · 최근 검색어

- Slug: `recent-searches` · Kind: component · Category: `search-discovery` (Search and discovery)
- Summary: Running or deleting past searches.
- Summary (ko): 전에 쓴 검색어를 다시 실행하거나 삭제

Recent searches list past queries, newest first, when the search box opens. Pressing one runs it again, and each has a remove button alongside Clear all, so people manage their own history.

## When to use

- Services where people repeat the same searches often.
- People pressed the search box but haven't typed yet.
- Retyping queries is a hassle.

## When not to use

- Several people share the device (offer a way to turn off history).
- Queries may be sensitive.
- Services where search is rare.

## Accessibility

- The list is a section connected to its heading, so it can be found by region name.
- Remove buttons have names that include the query, such as "Remove canvas bag".
- With no history, show a message instead of an empty list.

## Alternatives

- [Trending Searches](trending-searches.md) — Showing popular queries instead of your history.
- [Search Suggestions](search-suggestions.md) — Suggesting after typing starts.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/recent-searches)
