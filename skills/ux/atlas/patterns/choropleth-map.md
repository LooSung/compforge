# Choropleth Map · 단계 구분도

- Slug: `choropleth-map` · Kind: component · Category: `data-viz` (Data visualization)
- Summary: Colouring each region in a few steps by its value.
- Summary (ko): 지역마다 값을 몇 단계 색으로 칠해 비교하기

A choropleth map colours regions in a few steps by value so high and low areas stand out. Equal tiles keep large regions from looking more important, and pressing a legend step keeps only its regions in colour for comparison.

## Origin

Charles Dupin's 1826 map of education levels across France, shaded by region, is usually cited as the first.

## When to use

- Comparing values for fixed regions such as districts or provinces.
- The values make sense only together with where the regions are.
- Showing at a glance where values are high and low.

## When not to use

- Exact ranks matter (use a bar chart).
- The values grow with region size, like population counts (convert to rates first).
- There are so many regions that tiles become unreadable.

## Accessibility

- Make tiles roving-focus buttons and move to the nearest region in each direction with the arrow keys.
- Include the region, its value and its step in each tile's name.
- Expose legend step buttons with aria-pressed.
- Mark regions without data with hatching, not the lightest colour.

## Alternatives

- [Bar Chart](bar-chart.md) — Comparing regions' ranks exactly.
- [Heatmap](heatmap.md) — Comparing values on two axes by colour, without a map.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/choropleth-map)
