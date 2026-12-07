# Confirmation Dialog · 확인 다이얼로그

- Slug: `confirmation-dialog` · Kind: component · Category: `overlay` (Overlays)
- Summary: A dialog that asks once more before continuing.
- Summary (ko): 작업을 계속할지 한 번 더 묻는 창
- Compare: [Alert / Confirmation Dialog](../comparisons/alert-confirmation-dialog.md)

A confirmation dialog asks whether to continue or cancel right before something hard to undo. Wrapped in a Promise, it reads as one line, await confirm(), so each screen doesn't have to manage its own modal state.

## When to use

- People leave and discard unsaved changes.
- Right before something irreversible, such as deleting or resetting.
- A mistake would be costly, as with paying or sending.

## When not to use

- The action can be undone (a toast with undo interrupts less).
- You'd ask so often that people press confirm out of habit.
- The system raises an urgent situation first (use an alert dialog).

## Accessibility

- Open it with the native &lt;dialog> showModal() to trap focus and make the background inert.
- Put the cancel button first with initial focus, so pressing Enter out of habit doesn't run the action.
- Esc and a click on the backdrop count as cancel (false).
- Name the buttons for what will actually happen, such as Leave, instead of OK.

## Alternatives

- [Modal Dialog](modal-dialog.md) — A window that needs input or explanation beyond confirming.
- [Alert Dialog](alert-dialog.md) — A warning raised by the system, not by people.
- [Undo](undo.md) — Running first and offering undo.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/confirmation-dialog)
