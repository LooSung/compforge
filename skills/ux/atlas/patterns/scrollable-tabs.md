# Scrollable Tabs · 스크롤 탭

- Slug: `scrollable-tabs` · Kind: component · Category: `disclosure` (Disclosure)
- Summary: Scrolling tabs sideways when they overflow.
- Summary (ko): 탭이 넘칠 때 가로로 넘기기

Scrollable tabs let people scroll sideways when there are too many tabs for one row. Arrows at both ends scroll them, and the selected tab always moves into view.

## When to use

- There are many tabs with short names, such as product categories.
- Tabs are wider than the screen on mobile.
- The most-used tabs come first.

## When not to use

- There are only three or four tabs (use ordinary tabs).
- People need to compare every option at a glance (use filter chips or a select).
- Tab names are long.

## Accessibility

- Follow the WAI-ARIA tabs pattern, connecting tablist, tab, and tabpanel; ←/→ and Home/End move between tabs.
- Keep the selected tab in view with scrollIntoView.
- The arrow buttons are a mouse aid, so they're left out of the Tab order.
- Mark the selected tab with weight and an underline.

## Alternatives

- [Tabs](tabs.md) — When there are only a few tabs.
- [Filter Chip](filter-chip.md) — Turning on several at once.
- [Horizontal Scroll](horizontal-scroll.md) — Swiping through cards.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/scrollable-tabs)
