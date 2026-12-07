# Multi-select · 멀티 셀렉트

- Slug: `multi-select` · Kind: component · Category: `selection` (Selection controls)
- Summary: Picking several items and showing them as chips.
- Summary (ko): 여러 개를 골라 칩으로 보여 주기

A multi-select opens a list from a button where people check several items, and shows the chosen ones as chips. It takes several values without taking much room.

## When to use

- There are five or more options and people choose several.
- It must take little room in a form.
- People need to remove chosen items one by one.

## When not to use

- There are only a few options (lay them out as checkboxes or filter chips).
- People need to add values not in the list (use a tag input).
- Only one is chosen (use a select).

## Accessibility

- The button connects to the list with aria-haspopup="listbox" and aria-expanded, and its name includes the number chosen.
- The list is an aria-multiselectable listbox, and each option has aria-selected.
- ↑/↓ move, Space or Enter chooses, and closing with Esc or Tab returns focus to the button.
- Each chip has a remove button with a name such as "Remove development".

## Alternatives

- [Checkbox](checkbox.md) — Few enough options to lay out.
- [Tag Input](tag-input.md) — Stacking values people type themselves.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/multi-select)
