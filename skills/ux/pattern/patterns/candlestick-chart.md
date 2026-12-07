# Candlestick Chart · 캔들스틱 차트

- Slug: `candlestick-chart` · Kind: component · Category: `data-viz` (Data visualization)
- Summary: Drawing each day's open, high, low and close as one candle.
- Summary (ko): 하루의 시가·고가·저가·종가를 봉 하나로 그리기

A candlestick chart draws each period's open and close as a body and its high and low as a wick, showing how far the price moved. Korean markets use red for rising and blue for falling while many others use green for rising, so the direction also needs hollow and filled bodies and words.

## Origin

Traced to the 18th-century Japanese rice trader Munehisa Homma, who recorded rice prices this way.

## When to use

- Showing values where the range within each period matters, such as stocks, exchange rates or crypto.
- Comparing whether each day rose or fell together with how far it moved.
- Experienced users scan many days quickly.

## When not to use

- Only the closing trend matters (use a line chart).
- The audience is new to price charts.
- The values are a distribution rather than a sequence over time (use a box plot).

## Accessibility

- Make the chart a focusable group and move between days with ←/→.
- Write rise or fall, the change and all four prices in the readout.
- Draw days that close up hollow and the rest filled, so the direction reads without colour.
- Provide every price in a table.

## Alternatives

- [Line Chart](line-chart.md) — When only the closing trend matters.
- [Box Plot](box-plot.md) — Comparing distributions without a time order.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/candlestick-chart)
