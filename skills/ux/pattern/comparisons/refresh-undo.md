# Refresh / Undo

[Refresh](../patterns/refresh-button.md) vs [Undo](../patterns/undo.md) · Menus and icons

- Decide: Is new data needed, or should the last action be cancelled? — If new data → Refresh; If cancelling → Undo
- Question (ko): 새 데이터를 불러올까, 방금 작업을 취소할까?

Fetching the latest data again versus canceling the last action.

- Try: Compare reloading new content with canceling what you just did.

## Shared

- Both often use a curved arrow icon, which causes confusion.
- Pressing it changes what is on screen.
- As an icon alone, it needs an accessible name.

## Differences

| Label | Refresh | Undo |
| --- | --- | --- |
| Does | Loads the latest data again | Cancels what was just done |
| Acts on | The whole screen or a list | The last action |
| Arrow | An arrow going round in a circle | An arrow curving back to the left |
| Example | Refresh the order list | Undo deleting a notice |
