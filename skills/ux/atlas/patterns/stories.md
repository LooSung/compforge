# Stories · 스토리

- Slug: `stories` · Kind: component · Category: `card-gallery` (Cards and galleries)
- Summary: Full-screen content you tap through.
- Summary (ko): 눌러 넘기는 전체 화면 콘텐츠

Stories show short pieces of content full screen, one at a time, moving on after a while or when people tap the side. Bars at the top show the current story's position among the rest.

## Origin

A format Snapchat introduced in 2013 and Instagram adopted under the same name in 2016, which made it widespread.

## When to use

- Light content to flick through, such as short news or today's menu.
- Mobile apps.
- There are only a few pieces of content.

## When not to use

- Text that takes time to read (auto-advance gets in the way).
- Information people need to find again.
- Desktop screens.

## Accessibility

- Previous, next, pause, and close are all named buttons.
- The pause button and a long press stop auto-advance (WCAG 2.2.2).
- With reduced motion, it doesn't advance on its own.
- The story title is read with aria-live when it changes.

## Alternatives

- [Carousel](carousel.md) — Moving through slides within a page.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/stories)
