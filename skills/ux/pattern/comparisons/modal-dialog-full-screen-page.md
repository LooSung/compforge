# Modal Dialog / Full-screen Page

[Modal Dialog](../patterns/modal-dialog.md) vs Full-screen Page · Notifications and overlays

- Decide: Is it done in a tap or two? — If short → Modal Dialog; If the input is long → Full-screen Page
- Question (ko): 지금 화면 위에서 끝날까, 새 화면이 필요할까?

Asking for a quick confirmation on top of the current screen versus moving to a new screen for longer input.

- Try: Confirm deleting an address, then go to the new address screen, and compare.

## Shared

- Both pause the current task to handle another.
- Both return to the original screen when done.

## Differences

| Label | Modal Dialog | Full-screen Page |
| --- | --- | --- |
| Content | A sentence and a button or two | Several fields |
| Screen behind | Dimmed but visible | Replaced |
| Going back | Cancel or Esc | Back |
| Example | Confirm address deletion | Enter a new address |
