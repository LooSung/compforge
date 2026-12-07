# Listbox · 리스트박스

- Slug: `listbox` · Kind: component · Category: `selection` (Selection controls)
- Summary: Choosing from a list that stays open.
- Summary (ko): 펼쳐진 목록에서 고르기

A listbox keeps its options open and lets people choose one. Each option can carry a description, and people move up and down with the keyboard to choose right away.

## When to use

- Each option needs a description, which is hard to fit in a dropdown.
- Places where the list can always be visible, such as settings.
- People scan quickly with the keyboard to choose.

## When not to use

- There are two to five options inside a form (a radio group is more familiar).
- Space is tight (use a select).
- The list is so long people need to search it (use a combobox).

## Accessibility

- As a WAI-ARIA listbox, the whole list is one Tab stop, and aria-activedescendant announces the current option.
- Moving with ↑/↓ and Home/End carries the selection along.
- Pressing a letter jumps to the option starting with it.
- The selected option shows with both a background color and a check mark.

## Alternatives

- [Radio Group](radio-group.md) — Short choices within a form.
- [Select](select.md) — When space is tight.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/listbox)
