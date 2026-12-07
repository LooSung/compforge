# Page Indicator · 페이지 점

- Slug: `page-indicator` · Kind: component · Category: `indicator` (Indicators)
- Summary: Dots showing the current slide of a carousel.
- Summary (ko): 캐러셀의 현재 위치 점

A page indicator uses dots to show which of a few screens people are on. The current dot differs in length as well as color.

## When to use

- Short sequences such as onboarding or carousels.
- You show the total and the current position together.
- Dots can be pressed to jump straight to a page.

## When not to use

- There are many pages (use numbers such as "3 / 12").
- Steps have names (use a stepper).
- Moving between pages of a list (use pagination).

## Accessibility

- When pressable, dots are buttons named "2 of 4" and the current one has aria-current.
- When not pressable, the position is given in visually hidden text.
- The current dot also differs in length, not color alone.
- The pressable area is larger than the dot.

## Alternatives

- [Stepper / Step Indicator](stepper.md) — Steps with names.
- [Pagination](pagination.md) — Moving between pages of a list.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/page-indicator)
