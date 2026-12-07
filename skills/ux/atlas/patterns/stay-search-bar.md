# Stay Search Bar · 숙소 검색 바

- Slug: `stay-search-bar` · Kind: component · Category: `booking` (Booking)
- Summary: One bar that takes the place, dates and guests in turn.
- Summary (ko): 여행지, 날짜, 인원을 한 줄에서 차례로 받는 검색 바

A single-line search bar split into place, dates and guests. Pressing a segment opens its panel below, and each choice moves on to the next empty segment so the bar fills in one pass.

## When to use

- Stays, flights or car rentals that need a place, dates and guests before searching.
- Search is the main action on the first screen.
- Showing the conditions above results in short form so people can change them.

## When not to use

- Searches with a single condition (use a search field).
- Many conditions that depend on each other and are better taken step by step.
- Three segments too narrow on a phone's first screen (collapse to one and expand to a full screen on tap).

## Accessibility

- Make each segment a button that reports whether its panel is open with aria-expanded.
- Read the chosen value with the segment's name, such as "Place, Seongsu".
- If search is pressed with a segment still empty, open that segment's panel and move focus there.

## Alternatives

- [Search Field](search-field.md) — Taking a single search term.
- [Date Range Picker](date-range-picker.md) — The panel the dates segment opens.
- [Guest Selector](guest-selector.md) — The panel the guests segment opens.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/stay-search-bar)
