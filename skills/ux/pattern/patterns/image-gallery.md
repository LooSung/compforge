# Image Gallery · 이미지 갤러리

- Slug: `image-gallery` · Kind: component · Category: `card-gallery` (Cards and galleries)
- Summary: A grid of thumbnails.
- Summary (ko): 썸네일 격자

An image gallery lines up small thumbnails under a large photo, and pressing a thumbnail swaps the large one. It's for looking at a product from several angles in turn.

## When to use

- People compare several photos, as for products or places to stay.
- There are a few to about ten photos.
- You show which photo people are looking at.

## When not to use

- Photos need to fill the screen (use a lightbox).
- There are very many photos (use a grid with a lightbox).
- There's only one photo.

## Accessibility

- Thumbnails are buttons with names such as "2 of 4, mug side and handle".
- The chosen thumbnail is marked with aria-current and a border.
- The large photo acts as an image with alt text.
- Thumbnail buttons connect to the large photo with aria-controls.

## Alternatives

- [Lightbox](lightbox.md) — Opening large and paging through.
- [Carousel](carousel.md) — Moving one at a time.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/image-gallery)
