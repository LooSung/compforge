# Image Trail · 이미지 트레일

- Slug: `image-trail` · Kind: component · Category: `cursor` (Cursor effects)
- Summary: Photos left behind along the pointer's path.
- Summary (ko): 포인터가 지난 자리에 사진이 남음

An image trail shows photos one by one along the path of the pointer and fades them out. It is decoration that hints at a large body of work; choosing a photo needs its own control.

## When to use

- The first screen of a portfolio.
- Wide areas with little text.
- When photos only need to set the mood.

## When not to use

- Places to read or choose.
- When each photo carries information.
- Mostly phone screens.

## Accessibility

- The photos are aria-hidden decoration and never block clicks.
- The number of photos at once is limited.
- Nothing is left on touch screens or with reduced motion.

## Alternatives

- [Image Gallery](image-gallery.md) — Letting people choose photos.
- [Cursor Trail](cursor-trail.md) — Dots instead of photos.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/image-trail)
