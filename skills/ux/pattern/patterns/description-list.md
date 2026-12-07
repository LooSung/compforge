# Description List · 정의 목록

- Slug: `description-list` · Kind: component · Category: `list-table` (Lists and tables)
- Summary: Pairs of labels and values.
- Summary (ko): 항목명과 값의 짝

A description list lays out information that comes in label and value pairs, such as an order number or payment method. Wide screens show two columns; narrow screens put the value under its label.

## When to use

- Order details, profiles, or product specs.
- You organize read-only information.
- Small actions such as copy sit next to values.

## When not to use

- Several items are compared (use a data table).
- Values must be edited in place (use a form).
- Ordinary lists that aren't pairs.

## Accessibility

- Use dl, dt, and dd so values are read with their names.
- Name the section with a heading.
- The copy button next to a value shows the result in words.
- The reading order stays the same on narrow screens.

## Alternatives

- [Data Table](data-table.md) — Comparing the same values across several items.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/description-list)
