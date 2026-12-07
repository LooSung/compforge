# Full Bleed · 풀블리드

- Slug: `full-bleed` · Kind: component · Category: `layout` (Layout)
- Summary: Extending an image or background to the edges of the screen.
- Summary (ko): 이미지나 배경을 화면 가장자리까지 확장

Full bleed keeps text at a comfortable reading width while letting photos and backgrounds stretch to the edges of the screen. Named grid lines do it without negative margins.

## When to use

- A large photo, map, or quote background in the middle of an article.
- You give a visual pause while keeping the text narrow.
- Section backgrounds on a landing page.

## When not to use

- The photo is small and would blur when stretched.
- The text already spans the full screen.
- Content that's hard to read when wide, such as tables or code.

## Accessibility

- Text keeps a comfortable measure (about 60 characters) so lines don't get too long.
- It doesn't use 100vw, so no horizontal scrollbar appears.
- Decorative images are aria-hidden, and informative ones have alt text.
- The DOM order is unchanged, so the reading flow isn't broken.

## Alternatives

- [Hero Section](hero-section.md) — A large visual on the first screen.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/full-bleed)
