# Hover Reveal · 호버 리빌

- Slug: `hover-reveal` · Kind: component · Category: `cursor` (Cursor effects)
- Summary: Pointing at a name shows its photo beside the pointer.
- Summary (ko): 이름을 가리키면 사진이 따라 나타남

A hover reveal keeps a plain list of names and shows the photo of the one people point at beside the pointer. The list stays short and people get a preview before choosing.

## When to use

- Lists led by names, such as works, articles or menus.
- When photos help but are not required.
- Wide screens.

## When not to use

- When people can only choose by the photo (use cards).
- Touch-only screens.
- Tight rows where the photo hides other names.

## Accessibility

- Focus shows the same photo at the end of the row.
- The photo is aria-hidden; names are enough to choose.
- The other names keep at least 4.5:1 contrast.
- Touch screens get the same function without the movement.

## Alternatives

- [Hover Card](hover-card.md) — Previewing details and links too.
- [Card Grid](card-grid.md) — Always showing the photos.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/hover-reveal)
