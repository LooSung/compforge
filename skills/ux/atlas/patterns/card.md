# Card · 카드

- Slug: `card` · Kind: component · Category: `card-gallery` (Cards and galleries)
- Summary: One tile with an image, a title, and a summary.
- Summary (ko): 이미지, 제목, 요약을 묶은 한 칸

A card bundles an image, a title, and a short summary into one box so many pieces of content can sit side by side. Pressing anywhere opens it, but the only link is the title, which keeps screen readers concise.

## When to use

- Lists of content with images, such as articles, products, or places.
- People scan many at a glance and choose.
- A card has one small action inside, such as save.

## When not to use

- Items are compared in detail (use a table).
- There's only a title and no image (use a list).
- A card holds many links and buttons.

## Accessibility

- The only link is the title, and a pseudo-element stretches it over the whole card, so pressing anywhere opens it.
- The save button sits above the link and works on its own, announcing its state with aria-pressed.
- The image area is decorative, so it's aria-hidden.
- Keyboard focus shows as an outline around the whole card.

## Alternatives

- [List](list.md) — Scanning without images.
- [Masonry Grid](masonry-grid.md) — Packing cards of different heights tightly.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/card)
