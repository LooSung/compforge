# Ken Burns Effect · 켄 번스 효과

- Slug: `ken-burns` · Kind: component · Category: `card-gallery` (Cards and galleries)
- Summary: A still photo that slowly zooms and drifts.
- Summary (ko): 정지 사진이 천천히 확대되고 이동

The Ken Burns effect slowly zooms and pans a still photo so it feels like film. Only the photo moves; the caption stays put so it is easy to read.

## Origin

It is named after documentary maker Ken Burns, who told stories by slowly zooming and panning over old photographs.

## When to use

- One large photo of a landscape or space.
- Light motion instead of a video.
- The first screen of a trip, stay or exhibition.

## When not to use

- When people need to read text or details in the photo.
- Lists where many photos would move at once.
- Small thumbnails.

## Accessibility

- It never stops by itself, so it has a pause button (WCAG 2.2.2).
- The caption stays still while the photo moves.
- With reduced motion, the photo stays still and the button is hidden.

## Alternatives

- [Parallax](parallax.md) — Layers moving with the scroll.
- [Carousel](carousel.md) — Paging through several photos.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/ken-burns)
