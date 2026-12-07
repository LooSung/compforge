# Blur-up Image · 흐린 이미지 로딩

- Slug: `blur-up-image` · Kind: component · Category: `loading` (Loading)
- Summary: An image that sharpens from a blurred preview.
- Summary (ko): 흐린 미리보기에서 선명해지는 이미지

A blur-up image shows a tiny blurred preview first and fades to the original when it arrives. Instead of an empty gray box, people see the photo's colors and composition early, so the wait feels shorter.

## When to use

- Photos are the focus, as in galleries, products, or article images.
- The layout and mood should come first even on slow networks.
- The server can deliver a small preview alongside.

## When not to use

- Small images such as icons or logos.
- Right after a user upload, when no preview can be made.
- Images where exact content matters (they might be misread while blurred).

## Accessibility

- The blurred preview is decorative, so it's alt="" and aria-hidden; only the original image has alt text.
- Reserve the final ratio from the start so the layout doesn't shift when the image arrives (CLS).
- The sharpening transition happens instantly under reduced motion.
- Cached images may finish before onLoad, so check the complete value too.

## Alternatives

- [Skeleton](skeleton.md) — Reserving space for content beyond images too.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/blur-up-image)
