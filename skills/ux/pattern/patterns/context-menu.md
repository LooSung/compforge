# Context Menu · 컨텍스트 메뉴

- Slug: `context-menu` · Kind: component · Category: `overlay` (Overlays)
- Summary: A menu opened by right-clicking or long-pressing an item.
- Summary (ko): 항목을 우클릭하거나 길게 눌러 여는 메뉴

A context menu appears where people right-click or long-press an object such as a file or message, listing what they can do with it. It's a fast shortcut for people who know it's there.

## When to use

- The same actions repeat for every object, such as files, messages, or table rows.
- You add fast shortcuts for experienced users.
- The screen is a canvas or editor where buttons are hard to lay out.

## When not to use

- It's the only way to do that action (right-click is easy to miss).
- It sits over links or body text, where the browser's own right-click menu is more useful.
- It's a main action that newcomers must know about.

## Accessibility

- With the object focused, Shift+F10 or the menu key also opens it, so it works without a mouse.
- On touch, a half-second long press opens it, and the first item gets focus.
- Use role="menu" and role="menuitem" with ↑↓, Home, and End; closing with Esc or Tab returns focus to the object.
- Offer the same actions through another button or menu on screen, so people who don't know about right-click can use them.

## Alternatives

- [Dropdown Menu](dropdown-menu.md) — Offering the same actions from a visible button.
- [Bottom Sheet](bottom-sheet.md) — Showing large choices after a long press on mobile.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/context-menu)
