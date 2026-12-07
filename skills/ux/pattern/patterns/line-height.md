# Line Height · 줄 간격

- Slug: `line-height` · Kind: concept · Category: `spacing` (Spacing)
- Summary: The distance between lines of text.
- Summary (ko): 글의 줄과 줄 사이 간격

Line height is the height of a line compared with the letter size. Korean body text reads well at around 1.6 times the size; large headings use less.

## When to use

- Body text of two or more lines.
- Long lines, where the next one is easy to lose: go wider.
- Large headings: go tighter.

## When not to use

- Setting the height of one-line buttons (use padding).
- Separating paragraphs (use margin).
- Fixed px values that overlap when text grows.

## Accessibility

- Content is not cut off at 1.5 times the letter size (WCAG 1.4.12).
- A unitless value follows the letter size.

## Alternatives

- [Letter Spacing](letter-spacing.md) — Adjusting space between letters.
- [Container Width](container-width.md) — Adjusting the length of a line.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/line-height)
