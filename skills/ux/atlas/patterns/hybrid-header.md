# Hybrid Header · 하이브리드 헤더

- Slug: `hybrid-header` · Kind: component · Category: `layout` (Layout)
- Summary: A header that hides on downward scroll and returns on upward scroll.
- Summary (ko): 아래로 스크롤할 때 숨기고 위로 올리면 다시 나타나는 헤더

Clears the top bar while reading down to maximize vertical space, then slides it back immediately when the user scrolls upward.

## When to use

- Mobile feeds, news, or search lists that need both reading space downward and instant navigation upward.
- Long pages where a permanently fixed bar feels cramped but scrolling all the way back up is tedious.
- Paired with a scroll-direction threshold (8px+) so tiny gestures do not flicker the bar.

## When not to use

- Screens where status indicators or filters must remain visible while scrolling down.
- Short pages or wide desktop viewports where hiding the header feels distracting.
- Tool-heavy interfaces where users may not expect to scroll up to recover hidden controls.

## Accessibility

- Reveal the hidden header immediately whenever keyboard focus enters it (has-focus-visible).
- Keep the header visible while a dropdown or select control inside it is open.
- Switch visibility without slide motion when prefers-reduced-motion is enabled.
- The title inside the header is the screen's name, so it's an h element.

## Alternatives

- [Fixed Header](fixed-header.md) — Keeps the top header visible in both scroll directions.
- [Sticky Header](sticky-header.md) — Docks only within a section after a leading banner scrolls past.
- [Back to Top](back-to-top.md) — A button to jump back to the start instead of revealing a header.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/hybrid-header)
