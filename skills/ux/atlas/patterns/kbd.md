# Kbd · 단축키 표시

- Slug: `kbd` · Kind: component · Category: `indicator` (Indicators)
- Summary: Keys to press, drawn as key caps.
- Summary (ko): 눌러야 할 키를 키 모양으로 표시

Kbd draws the keys to press, such as ⌘ B, as key caps. Placed next to a button, it tells people the same action works from the keyboard.

## When to use

- Showing the shortcut for the same action next to a button or menu item.
- Explaining which keys to press in help text.
- Letting frequent users work quickly without a mouse.

## When not to use

- Phone screens with no shortcuts.
- Writing one key for every system (show ⌘ and Ctrl separately).
- Adding it to every button until the screen is crowded (keep it in menus or tooltips).

## Accessibility

- Symbol keys such as ⌘ get a hidden spoken name such as Command.
- A button with a shortcut announces the same keys with aria-keyshortcuts.
- Avoid combinations that screen readers or browsers already use.

## Alternatives

- [Tooltip](tooltip.md) — Showing the shortcut only when hovering the button.
- [Command Palette](command-palette.md) — Searching for an action and running it.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/kbd)
