# Scroll Shadows · 스크롤 그림자

- Slug: `scroll-shadows` · Kind: component · Category: `navigation` (Navigation)
- Summary: Shading only the edges where more content is waiting.
- Summary (ko): 더 읽을 내용이 남은 쪽 가장자리에만 그림자 표시

Scroll shadows shade the top or bottom edge of a fixed-height scroll area wherever content is hidden. At the start only the bottom is shaded, halfway both edges are, and at the end only the top remains, pointing to where there is more to read.

## When to use

- A list scrolls inside a box of fixed height, such as a modal, side panel or card.
- Scrollbars are hidden by the platform (macOS, mobile), yet people need to know there is more content.
- You want to show which direction, up or down, still has content.

## When not to use

- The whole page scrolls (the browser's scrolling and a scroll progress bar are enough).
- The list is short and usually fits (size the box to its content instead of adding shadows).
- Showing a few items and expanding the rest works better (use read more).

## Accessibility

- Give the scroll box role="region", an accessible name and tabIndex=0 so keyboard users can focus it and scroll with the arrow keys.
- The shadows are decorative: hide them with aria-hidden and turn off pointer events so they never block clicks on the content beneath.
- Do not rely on the shadow alone; choose a height that leaves a row partly visible as a second hint that content continues.
- Turn off or shorten the shadow transition when prefers-reduced-motion is set.

## Alternatives

- [Scroll Progress](scroll-progress.md) — Showing how much of a long article has been read, as a proportion.
- [Horizontal Scroll](horizontal-scroll.md) — Letting people browse cards sideways.
- [Read More](read-more.md) — Showing part of the content and expanding it instead of a scroll box.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/scroll-shadows)
