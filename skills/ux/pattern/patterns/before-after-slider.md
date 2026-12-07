# Before/After Slider · 전후 비교

- Slug: `before-after-slider` · Kind: component · Category: `card-gallery` (Cards and galleries)
- Summary: Dragging the middle to compare two images.
- Summary (ko): 가운데를 끌어 두 이미지 비교

A before/after slider layers two images of the same scene and shows more of one as people drag the handle in the middle. It shows the difference before and after editing or renovation at a glance.

## When to use

- The difference is the point, as with photo editing, remodeling, or filters.
- The two images have the same composition.
- You want people to check the difference themselves.

## When not to use

- The compositions differ (place them side by side).
- Three or more are compared.
- The difference is too small to see.

## Accessibility

- The handle is a native range input laid over the image, so dragging, clicking, and the arrow keys all work.
- aria-valuetext reads both sides, such as "Before 50%, after 50%".
- The two images are decorative, so they're aria-hidden, and the label says what's compared.
- Focus shows as an outline.

## Alternatives

- [Image Gallery](image-gallery.md) — Switching between several photos.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/before-after-slider)
