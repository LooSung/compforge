# Skip Link · 건너뛰기 링크

- Slug: `skip-link` · Kind: component · Category: `navigation` (Navigation)
- Summary: A focus-revealed link that lets keyboard users skip past header navigation.
- Summary (ko): 키보드 사용자가 반복되는 상단 메뉴를 건너뛰고 본문으로 바로 이동하는 링크

Skip link is the first focusable element on a page, staying visually hidden until tabbed to so keyboard and screen-reader users can jump straight to the main content.

## When to use

- Any website with repeated top navigation, search bars, or utility menus across pages.
- Letting keyboard and screen-reader users jump straight to main content without tabbing through dozens of links.
- Meeting WCAG 2.4.1 (Bypass Blocks) accessibility requirements.

## When not to use

- Single-screen tools that have no repeated header navigation.
- Hiding the link permanently with display: none so sighted keyboard users can never see it on focus.

## Accessibility

- Place it as the very first focusable element, hidden visually with sr-only until it receives keyboard focus.
- Give the destination landmark or heading an id and tabIndex={-1} so keyboard focus actually moves there.
- Use clear destination text such as "Skip to main content".

## Alternatives

- [Back to Top](back-to-top.md) — Returning to the top heading from the bottom of a long page.
- [Table of Contents](table-of-contents.md) — Jumping between sections inside the main content.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/skip-link)
