# Image Accordion · 이미지 아코디언

- Slug: `image-accordion` · Kind: component · Category: `card-gallery` (Cards and galleries)
- Summary: A row of photos where the one you point at widens.
- Summary (ko): 가리킨 사진만 넓게 펼쳐지는 가로 묶음

An image accordion lines up narrow photos and widens the one people point at or press. Everything stays visible in a small space while one item opens up.

## When to use

- Three to six photos of equal weight.
- Items with short names, such as places or collections.
- Wide screens.

## When not to use

- So many items that the strips cannot be recognized.
- When the whole photo must be seen uncropped.
- Narrow phone screens (stack them or use a carousel).

## Accessibility

- Each photo is a button named with aria-label.
- aria-expanded reports the open photo.
- Focus and press open it too.
- With reduced motion, it opens at once.

## Alternatives

- [Carousel](carousel.md) — Paging through one large photo at a time.
- [Accordion](accordion.md) — Opening and closing text.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/image-accordion)
