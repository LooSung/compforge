# Scroll Progress · 스크롤 진행 바

- Slug: `scroll-progress` · Kind: component · Category: `indicator` (Indicators)
- Summary: A bar at the top showing how far you've read.
- Summary (ko): 문서에서 읽은 위치를 위쪽 막대로 표시

Scroll progress fills a thin bar at the very top as people read a long article, so they can tell at a glance how much is left.

## When to use

- Long texts read to the end, such as articles or guides.
- Mobile, where the scrollbar is hard to see.
- Knowing how much is left helps reading.

## When not to use

- Short texts.
- Screens with no fixed end, such as lists or feeds.
- Places where it could be confused with page loading (keep it apart from a top loading bar).

## Accessibility

- The bar is a visual aid, so it's aria-hidden; the scrollbar and document structure already give the position.
- Only transform changes, so it stays light while scrolling.
- Register the scroll listener as passive.
- The text area takes focus and can be scrolled with the keyboard.

## Alternatives

- [Table of Contents](table-of-contents.md) — Also showing which section.
- [Top Loading Bar](top-loading-bar.md) — Showing that something is loading.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/scroll-progress)
