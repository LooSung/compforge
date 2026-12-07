# Sticky Header · 스티키 헤더

- Slug: `sticky-header` · Kind: component · Category: `layout` (Layout)
- Summary: A header that starts in flow and docks once it reaches the top.
- Summary (ko): 원래 자리에 있다가 상단에 닿는 순간부터 붙는 헤더
- Compare: [Fixed Header / Sticky Header](../comparisons/fixed-header-sticky-header.md)

Sits below a leading banner or summary in normal document flow, then sticks to the top edge as soon as the page scrolls past it.

## When to use

- Filters or section tabs placed below a banner, profile, or summary that dock only while scrolling through the content.
- Section headers that stick within one group and scroll away naturally when the next section arrives.
- Keeping a pinned bar inside normal document flow without manual top-padding offsets.

## When not to use

- Global bars that must stay pinned at the very top from the start of the page.
- Layouts where an ancestor has overflow: hidden, which prevents sticky positioning from working.
- Multi-line tall bars on small screens.

## Accessibility

- position: sticky preserves document flow and DOM order, so the reading order stays natural.
- Add scroll-margin-top so the docked header does not cover headings on anchor jumps.
- Keep the bar's height constant before and after docking to avoid layout shifts.
- The title inside the header is the screen's name, so it's an h element.

## Alternatives

- [Fixed Header](fixed-header.md) — Pinned at the top from the start regardless of scroll.
- [Hybrid Header](hybrid-header.md) — Hides on downward scroll and returns on upward scroll.
- [Sticky Action Bar](sticky-action-bar.md) — Fixing the main action at the bottom.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/sticky-header)
