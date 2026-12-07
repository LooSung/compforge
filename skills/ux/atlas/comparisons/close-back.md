# Close / Back

[Close](../patterns/close-button.md) vs [Back](../patterns/back-navigation.md) · Menus and icons

- Decide: Does it end a window floating over the screen? — If it closes a window → Close; If it goes to the previous screen → Back
- Question (ko): 떠 있는 창을 닫을까, 이전 화면으로 돌아갈까?

Ending a floating window versus returning to a navigation step you visited.

- Try: Compare closing a floating window with going back to the previous screen.

## Shared

- Leaves what is on screen and returns to what came before.
- Sits as an icon in a top corner.
- As an icon alone, it needs an accessible name.

## Differences

| Label | Close | Back |
| --- | --- | --- |
| Icon | X | Left arrow |
| Acts on | A floating window, sheet or modal | The screen the user came to |
| After | The screen under the window shows again | Goes to the previous screen |
| Position | Top right | Top left |
