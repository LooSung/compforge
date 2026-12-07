# Dropdown Menu · 드롭다운 메뉴

- Slug: `dropdown-menu` · Kind: component · Category: `overlay` (Overlays)
- Summary: A list of actions that opens from a button.
- Summary (ko): 버튼을 누르면 펼쳐지는 동작 목록
- Compare: [Popover / Dropdown Menu](../comparisons/popover-dropdown-menu.md), [Select / Dropdown Menu](../comparisons/select-dropdown-menu.md)

A dropdown menu lists related actions right below a button. Actions people use less often are kept in one place and come out only when needed, which keeps the screen tidy.

## When to use

- Each item needs several actions, such as rename, duplicate, and delete.
- There's no room to lay out every action as a button.
- You hide rarely used secondary actions so the main ones stand out.

## When not to use

- It's an input that picks one value (use a select or a radio group).
- Even the most frequent action would be hidden in the menu.
- There are only two actions, which can be shown as buttons.

## Accessibility

- Give the trigger aria-haspopup="menu" and aria-expanded, the menu role="menu", and items role="menuitem".
- Opening with Enter, Space, or ↓ focuses the first item and ↑ the last; ↑↓, Home, and End move between items.
- Typing a letter moves to the next item starting with it, skipping disabled items.
- Esc closes it and returns focus to the trigger; icon-only triggers get an aria-label.

## Alternatives

- [Context Menu](context-menu.md) — The same list of actions, opened by right-click or long press.
- [Bottom Sheet](bottom-sheet.md) — Gathering actions at the bottom, within easy reach on mobile.
- [Select](select.md) — Choosing a value rather than an action.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/dropdown-menu)
