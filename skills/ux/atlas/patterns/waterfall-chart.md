# Waterfall Chart · 폭포 차트

- Slug: `waterfall-chart` · Kind: component · Category: `data-viz` (Data visualization)
- Summary: Stacking increases and decreases in order up to the result.
- Summary (ko): 늘고 준 항목을 차례로 쌓아 결과까지 표시

A waterfall chart starts from an opening value, stacks increases and decreases in turn as floating bars, and ends with the result. From revenue to net profit, it shows at a glance how much each item moved the result.

## When to use

- You explain increases and decreases step by step, such as from revenue to net profit.
- You look at amounts coming in and going out, such as stock or headcount.
- You find what changed the result the most.

## When not to use

- The items have no order or cumulative relation (use a bar chart).
- Changes in the value itself over time (use a line chart).
- There are more than ten steps.

## Accessibility

- Increases and decreases are written with + and − signs along with color.
- Each bar has its value in text, and pointing at it reads the running total.
- The table view lists the change and the running total together.

## Alternatives

- [Bar Chart](bar-chart.md) — Only comparing the size of each item.
- [Funnel Analysis](funnel-analysis.md) — Seeing the number of people shrink at each step.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/waterfall-chart)
