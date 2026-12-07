# F-pattern · F 패턴

- Slug: `f-pattern` · Kind: component · Category: `layout` (Layout)
- Summary: Placing key takeaways across the top two lines and keywords down the left spine.
- Summary (ko): 글이 많은 화면에서 위쪽 두 줄과 왼쪽 축을 따라 핵심 키워드를 배치

An F-pattern structures text-heavy pages around two horizontal scans at the top and a vertical scan down the left edge, front-loading headings with distinguishing words.

## When to use

- Text-heavy screens such as search results, news feeds, and documentation.
- Readers scan subheadings and leading words to pick items instead of reading every paragraph.
- Key takeaways sit in the top two bands and distinguishing keywords lead each left-aligned row.

## When not to use

- Sparse landing pages or promotional banners (a Z-pattern fits better).
- Image-led galleries or masonry grids.
- Lists where every row starts with the same boilerplate words, hiding differences along the left edge.

## Accessibility

- Use semantic headings (h3, h4) and lists (ul, li) so screen reader navigation matches visual scanning.
- The scanning path overlay is decorative and marked aria-hidden.
- Front-loading keywords in the first one or two words also helps screen reader and zoomed users scan quickly.
- Keep line lengths comfortable and left-aligned to reduce reading fatigue.

## Alternatives

- [Z-pattern](z-pattern.md) — Eye flow for sparse landing screens.
- [Magazine Layout](magazine-layout.md) — Distinguishing featured and secondary stories by size and placement.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/f-pattern)
