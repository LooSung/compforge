# Command Palette · 커맨드 팔레트

- Slug: `command-palette` · Kind: component · Category: `overlay` (Overlays)
- Summary: A command box opened with ⌘K to search and run actions.
- Summary (ko): ⌘K로 열어 검색해서 실행하는 명령 창

A command palette opens with a keyboard shortcut; people type what they want to do and run the matching command right away. Features buried deep in menus are a few keystrokes away, which speeds up experienced users.

## When to use

- There are so many features and screens that menus alone make them hard to find.
- Experienced keyboard users need a shortcut.
- You let people find actions across areas such as documents, settings, and team management in one place.

## When not to use

- There are only a few features, which can be shown on screen.
- Main actions would be hidden only in the palette, where newcomers won't find them.
- Mobile is the main way people use it.

## Accessibility

- Make the input role="combobox" and the list role="listbox" with groups (role="group"), announcing the active item with aria-activedescendant.
- Focus stays in the input while ↑↓ move and Enter runs; Esc or a click on the backdrop closes it.
- Enter during Korean input composition only confirms the character and doesn't run a command.
- Add a button on screen that opens it too, so people who don't know the shortcut can open it.

## Alternatives

- [Dropdown Menu](dropdown-menu.md) — A few actions on one object.
- [Search Field](search-field.md) — Finding content rather than commands.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/command-palette)
