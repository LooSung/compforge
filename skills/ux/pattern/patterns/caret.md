# Caret ▾ · 캐럿

- Slug: `caret` · Kind: concept · Category: `icon-names` (Icon names)
- Summary: A small triangle for a dropdown.
- Summary (ko): 작은 삼각형, 드롭다운

The caret is a small filled triangle, named after the proofreading mark (^) for inserting text. Next to a button label, it says pressing opens a list to choose from.

## When to use

- Dropdown buttons that pick one value, such as sort or filter.
- The chosen value shows as the button text.
- The sort direction in a table header.

## When not to use

- Rows that lead into the next screen (use a chevron).
- Accordion expansion (a rotating chevron is more common).
- There's only the icon and no current value.

## Accessibility

- Give the button aria-haspopup and aria-expanded.
- The caret is decorative, so it's aria-hidden.
- Show the chosen value as the button text.
- Announce the result with role=status.

## Alternatives

- [Chevron ›](chevron.md) — Marking the next screen or expansion.
- [Select](select.md) — The full pattern for a choice input.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/caret)
