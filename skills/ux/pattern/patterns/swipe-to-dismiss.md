# Swipe to Dismiss · 끌어서 닫기

- Slug: `swipe-to-dismiss` · Kind: component · Category: `gesture` (Gestures)
- Summary: Dragging a sheet down to close it.
- Summary (ko): 시트를 아래로 끌어 닫기

Swipe to dismiss lets a bottom sheet follow the finger down from its handle and close once it passes a set distance. Released short of that, it springs back, so it doesn't close by accident.

## When to use

- Mobile sheets shown briefly, such as share or options.
- Closing must be easy with one hand.
- Nothing is lost by closing.

## When not to use

- Sheets with work in progress (confirm before closing).
- The sheet holds a long vertically scrolling list (put the gesture on the handle only).
- Desktop dialogs.

## Accessibility

- The close button and Esc also close it, so dragging isn't the only way.
- When it closes, focus returns to the button that opened the sheet.
- The drag area is limited to the handle so scrolling inside the sheet isn't blocked.
- The spring-back animation turns off with reduced motion.

## Alternatives

- [Bottom Sheet](bottom-sheet.md) — The structure and height of the sheet itself.
- [Modal Dialog](modal-dialog.md) — On desktop, or when confirmation is needed.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/swipe-to-dismiss)
