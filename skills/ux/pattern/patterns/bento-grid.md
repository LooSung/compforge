# Bento Grid · 벤토 그리드

- Slug: `bento-grid` · Kind: component · Category: `layout` (Layout)
- Summary: Fitting cells of different sizes together.
- Summary (ko): 크기가 다른 칸을 맞춰 채우기

A bento grid fills tiles of different sizes without gaps, like a lunch box, to introduce features. The largest tile carries the main point and the smaller ones support it.

## Origin

Named after a Japanese bento box divided into compartments: cells of different sizes packed into one tray. It became widely known through Apple's product pages.

## When to use

- A set of features on a product page.
- You gather information of different importance on one screen.
- Wide screens.

## When not to use

- All items are equally important (use a responsive grid).
- Explanations whose reading order matters (use a list).
- Cells get too small on narrow screens (stack them in one column).

## Accessibility

- Keep the DOM in reading order and change cell sizes only with grid spans.
- Put the most important content in the largest cell, which is also the first.
- Keep the contrast between text and background inside tiles.
- On narrow screens, stack in one column so it stays readable when zoomed.

## Alternatives

- [Responsive Grid](responsive-grid.md) — Same-size cells.
- [Magazine Layout](magazine-layout.md) — Lead and supporting content.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/bento-grid)
