# Polar Area Chart · 극좌표 차트

- Slug: `polar-area-chart` · Kind: component · Category: `data-viz` (Data visualization)
- Summary: Cyclical values as slice lengths at equal angles.
- Summary (ko): 반복되는 값을 같은 각도의 조각 길이로 표시

A polar area chart divides a circle into equal angles and extends each slice outward by its value. For data that cycles, such as months or hours, it shows when values cluster; the radius grows with the square root so slice area matches the value.

## Origin

Famous as the chart Florence Nightingale drew in 1858 to show the causes of soldiers' deaths in the Crimean War, so it's also called a Nightingale rose.

## When to use

- Cyclical data, such as by month or hour.
- You show seasonality or a daily rhythm.
- There are 6 to 24 items.

## When not to use

- Precise value comparison (use a column chart).
- Items that don't cycle.
- Showing shares (use a pie chart).

## Accessibility

- Pointing at a slice shows its name and value in text.
- White borders between slices separate their edges.
- The table view lists every value.

## Alternatives

- [Column Chart](column-chart.md) — Comparing the same values precisely.
- [Radar Chart](radar-chart.md) — Comparing several scores as a shape.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/polar-area-chart)
