# Lightbox · 라이트박스

- Slug: `lightbox` · Kind: component · Category: `card-gallery` (Cards and galleries)
- Summary: Showing an image large and paging through.
- Summary (ko): 이미지를 크게 띄워 넘겨 보기
- Compare: [Lightbox / Modal Dialog](../comparisons/lightbox-modal-dialog.md)

A lightbox opens a small photo large over the screen and lets people page through left and right. It shows the photo's position, such as 2 of 4, with its caption, and closing it returns to the photo that was pressed.

## Origin

Named after the box lit from below that photographers laid film slides on. Lokesh Dhakar's 2005 JavaScript library Lightbox spread the name on the web.

## When to use

- People look closely at one photo from a list.
- People page through several photos large.
- Photos need enlarging on small screens.

## When not to use

- The photos are already large enough.
- Lots of information must be seen alongside the photo (use a detail page).
- People only choose one photo (use an image gallery).

## Accessibility

- Open a native dialog with showModal to block the page behind and trap focus.
- ←/→ page through photos, and closing with Esc returns focus to the thumbnail that was pressed.
- Announce the position ("2 of 4") with aria-live and show the caption in a figcaption.
- Thumbnail button names say what they open, such as "View Seoul Forest path large".

## Alternatives

- [Image Gallery](image-gallery.md) — Switching photos within the page.
- [Modal Dialog](modal-dialog.md) — Content other than photos.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/lightbox)
