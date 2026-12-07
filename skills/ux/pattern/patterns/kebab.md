# Kebab ⋮ · 케밥

- Slug: `kebab` · Kind: concept · Category: `icon-names` (Icon names)
- Summary: Three vertical dots for more actions on an item.
- Summary (ko): 세로 점 세 개, 항목별 더보기
- Compare: [Hamburger / Kebab](../comparisons/hamburger-kebab.md), [Kebab / Meatballs](../comparisons/kebab-meatballs.md)

The kebab icon is three dots in a column, named for looking like a kebab on a skewer. It sits at the end of each row in a list and gathers actions for that item only, such as rename and delete.

## When to use

- Each list item or card has extra actions.
- You hide rarely used actions.
- Toolbars in Android apps.

## When not to use

- Main actions (keep them as visible buttons).
- There's only one action (make it a button directly).
- You'd mix it with three horizontal dots (use one throughout a service).

## Accessibility

- Put the item name in the button name (More for meeting-notes.pdf) so it's clear which row's menu it is.
- Add aria-haspopup=menu and aria-expanded.
- When the menu opens, focus goes to the first item.
- The touch area is at least 32px.

## Alternatives

- [Meatballs ⋯](meatballs.md) — More, as three horizontal dots.
- [Dropdown Menu](dropdown-menu.md) — The structure of the menu itself.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/kebab)
