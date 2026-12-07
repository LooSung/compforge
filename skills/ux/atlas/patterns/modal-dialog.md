# Modal Dialog · 모달 다이얼로그

- Slug: `modal-dialog` · Kind: component · Category: `overlay` (Overlays)
- Summary: A dialog that pauses the current task for a decision.
- Summary (ko): 화면을 잠시 멈추고 중요한 결정을 받는 창
- Compare: [Lightbox / Modal Dialog](../comparisons/lightbox-modal-dialog.md), [Modal Dialog / Bottom Sheet](../comparisons/modal-dialog-bottom-sheet.md), [Modal Dialog / Full-screen Page](../comparisons/modal-dialog-full-screen-page.md), [Non-modal Popup / Modal Dialog](../comparisons/non-modal-popup-modal-dialog.md)

A modal dialog asks for a decision or a short input. While it's open, the rest of the page is unavailable.

## Origin

From "mode": while the window is open, the screen switches to a separate mode that responds only to it, so the page behind can't be used until it closes.

## When to use

- You need confirmation for something hard to undo, such as deleting or paying.
- You need an explicit decision before moving to the next step.
- You need a short input, such as a new name, in the current context.

## When not to use

- You're only reporting a simple change of state.
- It would interrupt the task for no good reason.
- You need a long form or several steps of input.

## Accessibility

- Use the native &lt;dialog> with showModal(), which traps focus inside and makes the background inert.
- Connect the title and description with aria-labelledby and aria-describedby.
- Esc closes it, and focus returns to the button that opened it.
- For destructive actions, put initial focus on the safe button (Cancel).

## Alternatives

- [Toast](toast.md) — A short message about a result.
- [Popover](popover.md) — Extra information that keeps the current context.
- [Drawer](drawer.md) — Relatively complex input.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/modal-dialog)
