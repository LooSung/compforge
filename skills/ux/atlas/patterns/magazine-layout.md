# Magazine Layout · 매거진 레이아웃

- Slug: `magazine-layout` · Kind: component · Category: `layout` (Layout)
- Summary: Lead and supporting content told apart by size and position.
- Summary (ko): 대표 콘텐츠와 보조 콘텐츠를 크기와 위치로 구분

A magazine layout shows one lead story large and stacks the rest small beside it, using size and position to show importance. On narrow screens, everything stacks in one column starting with the lead.

## When to use

- The front page of a magazine, news site, or blog.
- There's a clear lead story.
- Content with images.

## When not to use

- All articles are equally important (use a card grid).
- Chronological order matters (use a list).
- Articles without images.

## Accessibility

- The DOM order is lead story then supporting stories, matching the visual order.
- Titles are links, and each story is wrapped in an article.
- Images are decorative, so they're aria-hidden, and the titles carry the content.
- On narrow screens it stacks in one column, readable when zoomed.

## Alternatives

- [Card Grid](card-grid.md) — Articles of equal importance.
- [Bento Grid](bento-grid.md) — Introducing features.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/magazine-layout)
