# Menubar · 메뉴 바

- Slug: `menubar` · Kind: component · Category: `navigation` (Navigation)
- Summary: File, Edit and View menus across the top of a desktop app.
- Summary (ko): 데스크톱 앱 상단의 파일·편집·보기 메뉴

A menubar lines up menus of grouped commands, such as File, Edit and View, across the top of an app. Once one menu is open, pointing at another switches to it.

## When to use

- Desktop web apps with many commands, such as document editors or design tools.
- People used to desktop software look in File, Edit, View order.
- Finding every command in one place and learning shortcuts along the way.

## When not to use

- Site menus for moving between pages (use a navbar).
- Only a few commands (a button or a dropdown menu is enough).
- Phone screens (there is no room for menus across the top).

## Accessibility

- Use role="menubar" with menu and menuitem, and make the whole bar a single Tab stop.
- ← → move between menus, ↓ opens, ↑ ↓ move between items, and Esc closes.
- Show shortcuts beside the items so people learn to work without a mouse.

## Alternatives

- [Dropdown Menu](dropdown-menu.md) — Attaching a few commands to one button.
- [Command Palette](command-palette.md) — Finding commands by name and running them.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/menubar)
