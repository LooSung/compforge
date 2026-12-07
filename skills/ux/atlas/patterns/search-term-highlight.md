# Search Term Highlight · 검색어 강조

- Slug: `search-term-highlight` · Kind: component · Category: `search-discovery` (Search and discovery)
- Summary: Marking the parts of a result that match the query.
- Summary (ko): 결과 문구에서 검색어와 맞는 부분 표시

Search term highlight marks the parts of a result that match the query. Each space-separated word is matched separately and case doesn't matter, and the text itself isn't changed, so it reads the same.

## When to use

- You show right away why a result came up.
- Titles are long and the query is hard to spot.
- You show which words matched a multi-word query.

## When not to use

- The letters don't match, as with spelling corrections or synonyms.
- So much is highlighted that sentences are hard to read.
- Emphasis unrelated to the search.

## Accessibility

- Matches are mark elements, so the meaning comes across too.
- Weight changes along with the background color, so it isn't color alone.
- Regular expression special characters are escaped so any query is handled safely.

## Alternatives

- [Search Suggestions](search-suggestions.md) — Bolding the part being added while typing.
- [Search Filters](search-filters.md) — When results need narrowing.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/search-term-highlight)
