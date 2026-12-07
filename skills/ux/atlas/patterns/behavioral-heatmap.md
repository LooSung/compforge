# Behavioral Heatmap · 행동 히트맵

- Slug: `behavioral-heatmap` · Kind: concept · Category: `ux-research` (UX research)
- Summary: Comparing where people click and how far they scroll.
- Summary (ko): 클릭과 스크롤 위치의 분포 비교

A behavioral heatmap overlays in color where many visitors clicked on a page and how far they scrolled. It finds clicks piling up on things that can't be clicked and scrolling that stops before important content.

## When to use

- You review the layout of a page with many visitors.
- You look for buttons that aren't pressed or elements pressed by mistake.
- You set the order of content on a long page.

## When not to use

- You need to know why people clicked there (use a usability test).
- There are few visitors.
- Layouts differ so much by screen size that mixing them misleads.

## Accessibility

- Keep in mind that keyboard and screen reader use doesn't show up as click positions.
- Look at the data split by device and screen width.
- Mask personal information so typed input isn't recorded.

## Alternatives

- [Funnel Analysis](funnel-analysis.md) — Seeing how many drop off at each step.
- [Usability Test](usability-test.md) — Seeing the reasons behind behavior.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/behavioral-heatmap)
