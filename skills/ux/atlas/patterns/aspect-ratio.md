# Aspect Ratio · 화면비

- Slug: `aspect-ratio` · Kind: concept · Category: `foundations` (Design foundations)
- Summary: The width-to-height ratio of photos and video.
- Summary (ko): 사진과 영상의 가로세로 비율

Aspect ratio is the width-to-height ratio of a photo or video. The same photo loses different parts at each ratio. Reserving the space by ratio stops the page from jumping when a photo loads late.

## When to use

- Lining up photos of different sizes in a list.
- Reserving space before a photo loads.
- Embedding video and maps.

## When not to use

- Cropping photos with text in them.
- Documents and plans that must be seen whole.
- Text boxes that grow with their content.

## Accessibility

- Alt text covers important information in a cropped part (WCAG 1.1.1).
- Boxes with text do not fix their height by ratio (WCAG 1.4.4).

## Alternatives

- [Masonry Grid](masonry-grid.md) — Keeping original ratios.
- [Responsive Grid](responsive-grid.md) — Changing columns by screen width.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/aspect-ratio)
