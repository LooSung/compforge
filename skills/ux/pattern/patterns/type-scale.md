# Type Scale · 글자 크기 단계

- Slug: `type-scale` · Kind: concept · Category: `foundations` (Design foundations)
- Summary: The ratio that sets text sizes.
- Summary (ko): 글자 크기를 정하는 비율

A type scale sets the heading, subheading and body sizes by one ratio. Too small a step hides which line is the heading; too large a step lets the heading crowd out the body.

## When to use

- When text sizes differ from screen to screen.
- Telling headings from body at a glance.
- When new text sizes need a rule.

## When not to use

- Short screens with a single text style.
- Carrying a large ratio over to a narrow screen.
- When weight alone is enough.

## Accessibility

- Content is not cut off when text is enlarged to 200% (WCAG 1.4.4).
- Large text alone is not a heading, so use heading tags too (WCAG 1.3.1).

## Alternatives

- [Font Weight](font-weight.md) — Making a difference at the same size.
- [Line Height](line-height.md) — Adjusting line spacing to the size.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/type-scale)
