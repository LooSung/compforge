# Breakpoints · 브레이크포인트

- Slug: `breakpoints` · Kind: concept · Category: `foundations` (Design foundations)
- Summary: The screen widths where the layout changes.
- Summary (ko): 레이아웃을 바꾸는 화면 너비 기준

The points where the number of columns or the menu style changes with screen width. Changing only where content gets cramped or lines get too long, rather than adding one per device width, keeps the list short and long-lived.

## Origin

Ethan Marcotte introduced changing layouts with media queries in his 2010 article "Responsive Web Design", and CSS media queries became a W3C Recommendation in 2012.

## When to use

- Changing the number of columns or the menu with screen width.
- Setting responsive rules in a design system.
- Handling content that breaks easily on narrow screens, such as tables and charts.

## When not to use

- Adding a breakpoint for each device width.
- A component should adapt to the size of its container (container queries fit better).

## Accessibility

- Keep content readable without horizontal scrolling at 400% zoom (WCAG 1.4.10).
- Keep the reading order the same when the layout changes.

## Alternatives

- [Container Width](container-width.md) — Limiting line length.
- [Gutter](gutter.md) — Setting the space between columns.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/breakpoints)
