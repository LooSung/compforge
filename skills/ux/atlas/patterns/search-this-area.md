# Search This Area · 이 지역 다시 검색

- Slug: `search-this-area` · Kind: component · Category: `search-discovery` (Search and discovery)
- Summary: Keeping results while the map moves and replacing them on request.
- Summary (ko): 지도를 옮겨도 결과는 유지하고 버튼을 눌러 새 영역으로 교체

Search this area keeps the current results while people move the map, then swaps pins, list and count for the new area together when they press a "Search this area" button. Results never shift while people are looking around.

## When to use

- Results appear on a map and in a list together, as with stays, stores or homes.
- Results changing on every small map move would make people lose what they were looking at.
- Searches are costly enough that re-searching on every move is a burden.

## When not to use

- There are few enough results to show all of them across the map at once.
- Moving the map is itself the search intent, as in pure exploration (consider refreshing as the map moves).
- Results are shown as a list without a map (use search filters).

## Accessibility

- Give the map a name and tabIndex so it can be focused and moved with the arrow keys.
- Show the "Search this area" button only after the map moves, as an ordinary button outside the map in the tab order.
- Announce the result count with role="status" so the change is heard.
- Make the pins' information (price, name) readable in the list in the same order.

## Alternatives

- [Search Filters](search-filters.md) — Narrowing results by criteria rather than by area.
- [Infinite Scroll](infinite-scroll.md) — Loading more of the list as people scroll.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/search-this-area)
