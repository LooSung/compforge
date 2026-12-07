# Swipe to Delete · 스와이프 삭제

- Slug: `swipe-to-delete` · Kind: component · Category: `gesture` (Gestures)
- Summary: Swiping a row sideways to delete it.
- Summary (ko): 행을 옆으로 밀어 지우기

Swipe to delete reveals a delete button behind a row when people swipe it left, and deletes right away on a long swipe to the end. An undo appears right after, so an accidental swipe can be fixed.

## When to use

- Mobile lists people tidy often, such as email or tasks.
- There's no room to show a delete button on every row.
- Undo can be offered alongside.

## When not to use

- Irreversible deletion (use a confirmation dialog).
- Mouse-driven desktop tables (use a button at the end of the row, or select and delete in bulk).
- A row contains content that scrolls sideways.

## Accessibility

- The delete button is a real button, so tabbing to it slides the row and reveals it, allowing deletion without the gesture.
- Put the item name in the button name (Delete meeting notes cleanup) so screen reader users know what's being deleted.
- Announce the result and undo with role=status.
- touch-action: pan-y leaves vertical scrolling untouched.

## Alternatives

- [Undo](undo.md) — Offering a chance to take it back right after deleting.
- [Confirmation Dialog](confirmation-dialog.md) — Irreversible deletion.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/swipe-to-delete)
