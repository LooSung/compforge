# Back to Top · 맨 위로

- Slug: `back-to-top` · Kind: component · Category: `navigation` (Navigation)
- Summary: A way back to the start of a long page.
- Summary (ko): 긴 페이지에서 처음으로 돌아가기

A back-to-top button appears only after people scroll well down a long page and takes them back to the top. It then moves focus to the top heading so keyboard users continue from the start.

## When to use

- Pages with very long lists or texts.
- People need to get back to the top menu on mobile.
- Infinite scroll lists.

## When not to use

- Short pages.
- There's no reason to go back to the top.
- It would overlap other floating buttons.

## Accessibility

- The button says "Back to top" in words.
- Along with scrolling, move focus to the top heading.
- With reduced motion, jump without smooth scrolling.
- It appears only after scrolling far enough, so it doesn't cover the screen.

## Alternatives

- [Table of Contents](table-of-contents.md) — Jumping straight to the section you want.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/back-to-top)
