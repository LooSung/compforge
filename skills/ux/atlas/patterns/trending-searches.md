# Trending Searches · 인기 검색어

- Slug: `trending-searches` · Kind: component · Category: `search-discovery` (Search and discovery)
- Summary: Popular searches, with the period they cover.
- Summary (ko): 집계 기간과 함께 많이 찾는 검색어

Trending searches rank queries that are popular or rising. They state when and over what period they were counted, and rank changes are shown with a symbol and also as text for screen readers.

## When to use

- Giving a starting point to people who haven't decided what to look for.
- Interests change quickly, as with seasons or events.
- The search box is empty.

## When not to use

- You can't state the counting period or criteria.
- Search volume is too low for the ranking to mean anything.
- You'd mix ads in as popular queries (disguised ads).

## Accessibility

- The ranking is an ol list, so the position is read along with it.
- The ▲▼ marks are aria-hidden, and words such as up and down are read separately.
- The counting basis is always visible as text beside the heading.

## Alternatives

- [Recent Searches](recent-searches.md) — Reusing queries you searched before.
- [Disguised Ads](disguised-ads.md) — Seeing the problem with dressing ads up as popular items.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/trending-searches)
