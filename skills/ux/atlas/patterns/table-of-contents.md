# Table of Contents · 목차

- Slug: `table-of-contents` · Kind: component · Category: `navigation` (Navigation)
- Summary: A table of contents that follows the scroll position.
- Summary (ko): 스크롤 위치를 따라가는 목차

A table of contents lists the sections of a long document alongside it and marks the one being read, so people can check where they are and jump to any section.

## When to use

- Long texts with many sections, such as documentation and guides.
- There's spare room beside the text on wide screens.
- Showing the reading position would help.

## When not to use

- Short texts with only two or three sections.
- Small screens (use a collapsible contents or a list at the top).
- App screens rather than texts.

## Accessibility

- Mark the current section with aria-current="location" and a bold line.
- Links are real anchors, so pressing one moves to that section.
- Even if the last section is too short to reach the top, it's marked when scrolled to the end.
- Name the nav "Contents".

## Alternatives

- [Back to Top](back-to-top.md) — Returning to the start of a long page.
- [Tabs](tabs.md) — Showing one section at a time.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/table-of-contents)
