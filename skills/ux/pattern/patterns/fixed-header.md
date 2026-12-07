# Fixed Header · 고정 헤더

- Slug: `fixed-header` · Kind: component · Category: `layout` (Layout)
- Summary: A header pinned to the top edge from the start of the page.
- Summary (ko): 처음부터 끝까지 화면 맨 위에 항상 고정되는 헤더
- Compare: [Fixed Header / Sticky Header](../comparisons/fixed-header-sticky-header.md)

Keeps the title and primary controls fixed at the very top regardless of scroll position. Because fixed positioning leaves document flow, pair it with top padding on the content below.

## When to use

- Global navigation, search, or notifications that must stay reachable from any scroll position.
- A single-line header (48–56px tall) that does not crowd the main content.
- Dashboards where current context and primary tools need to remain visible at all times.

## When not to use

- Long reading-focused articles or small mobile screens where vertical space matters most.
- Filters or section tabs that should dock only after scrolling past a top banner or hero.
- Multi-line tall headers.

## Accessibility

- Because position: fixed leaves document flow, add matching top padding to the content underneath so nothing starts hidden.
- Set scroll-margin-top so anchor jumps and keyboard focus are not covered by the fixed bar.
- Keep enough background opacity so header text stays legible when content scrolls beneath it.
- The title inside the header is the screen's name, so it's an h element.

## Alternatives

- [Sticky Header](sticky-header.md) — Stays in flow and docks only when reaching the top.
- [Hybrid Header](hybrid-header.md) — Hides on downward scroll and returns on upward scroll.
- [Sticky Action Bar](sticky-action-bar.md) — Fixing the main action at the bottom.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/fixed-header)
