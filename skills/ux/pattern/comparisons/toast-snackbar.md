# Toast / Snackbar

[Toast](../patterns/toast.md) vs [Snackbar](../patterns/snackbar.md) · Notifications and overlays

- Decide: Is there anything for the user to press after the message? — If not → Toast; If so → Snackbar
- Question (ko): 결과만 짧게 알릴까, 되돌리기 동작도 붙일까?

Telling only the result, versus giving an action to go on with.

- Try: Archive the same notice and check whether it can be undone.

## Shared

- Shows briefly, then goes away on its own.
- Carries light news, such as a finished task or a change of state.
- Appears in response to what the user just did, such as saving, copying or deleting.
- Usually floats over the bottom of the screen without pushing the layout.
- The rest of the screen stays usable while it shows.

## Differences

| Label | Toast | Snackbar |
| --- | --- | --- |
| Action | None | One, such as undo or retry |
| Purpose | Reports a result or status | Reports a result and lets the user respond right away |
| Time on screen | Short (4 seconds in the demo) | Long enough to press (8 seconds in the demo) |
| Example | Text copied | Moved to trash · Undo |
