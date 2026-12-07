# Long Press · 길게 누르기

- Slug: `long-press` · Kind: component · Category: `gesture` (Gestures)
- Summary: Pressing and holding to open a hidden menu.
- Summary (ko): 꾹 눌러 숨은 메뉴 열기

A long press opens hidden actions such as reply and copy when an item is held for about half a second. The item shrinks slightly while held to show it's responding, and moving the finger cancels it so it isn't confused with scrolling.

## When to use

- A tap opens, and extra actions live elsewhere, as with messages or photos.
- You hide rarely used actions from the screen.
- You need the equivalent of a desktop right-click menu.

## When not to use

- Main actions (keep them as visible buttons).
- There's no way to tell people a long press is possible.
- It sits where other press-and-hold gestures live.

## Accessibility

- Right-click, Shift+F10, and the menu key open the same menu.
- Add "long press for more" to the button name to signal hidden actions.
- When the menu opens, focus goes to the first item, and Esc closes it.
- Moving more than 8px cancels it, so it doesn't open by mistake while scrolling.

## Alternatives

- [Dropdown Menu](dropdown-menu.md) — Opening hidden actions from a button.
- [Context Menu](context-menu.md) — Used together with right-click.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/long-press)
