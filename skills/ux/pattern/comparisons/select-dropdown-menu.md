# Select / Dropdown Menu

[Select](../patterns/select.md) vs [Dropdown Menu](../patterns/dropdown-menu.md) · Selection and components

- Decide: Is the choice saved later with the form? — If saved → Select; If it runs now → Dropdown Menu
- Question (ko): 값을 고르는 건가요, 명령을 고르는 건가요?

Keeping a chosen value in a form versus running a command the moment it is picked.

- Try: Change the delivery method, then pick an item from the order menu, and see what stays on screen.

## Shared

- Both open a list on click and take one choice.
- When the list closes, only the trigger stays.

## Differences

| Label | Select | Dropdown Menu |
| --- | --- | --- |
| What you pick | A value | A command |
| Afterwards | The choice stays on the button | It runs and the menu closes |
| Form submit | The value is submitted | Not part of the form |
| Example | Delivery method | Cancel order, view receipt |
