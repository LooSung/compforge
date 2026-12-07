# Pinch to Zoom · 핀치 줌

- Slug: `pinch-to-zoom` · Kind: component · Category: `gesture` (Gestures)
- Summary: Zooming with two fingers.
- Summary (ko): 두 손가락으로 확대하기

Pinch to zoom enlarges a map or photo when two fingers spread and shrinks it when they pinch. The zoom level is shown as text, along with zoom in, zoom out, and reset buttons that do the same.

## When to use

- Images whose details matter, such as maps, photos, or plans.
- People move between the whole and parts on small screens.
- Trackpad and Ctrl+wheel zoom are supported too.

## When not to use

- Zooming the whole page (don't block browser zoom).
- Body text (use the text size setting).
- Small images with nothing more to see when zoomed.

## Accessibility

- Zoom in, zoom out, and reset buttons make it usable without two fingers (WCAG 2.5.1).
- Announce the zoom level with aria-live and include it in the image's name.
- Don't block page zoom with things like user-scalable=no.
- Put touch-action: none only on the image area.

## Alternatives

- [Lightbox](lightbox.md) — Viewing a photo large.
- [Image Gallery](image-gallery.md) — Paging through several photos.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/pinch-to-zoom)
