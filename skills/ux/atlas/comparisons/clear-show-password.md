# Clear / Show Password

[Clear](../patterns/clear-button.md) vs [Show Password](../patterns/password-field.md) · Input and forms

- Decide: Does it remove the value? — If so → Clear; If it only shows it → Show Password
- Question (ko): 입력값을 비울까, 가린 값을 보여줄까?

Emptying the input versus changing how the kept value is shown.

- Try: Press the button that clears the input and the one that shows the value.

## Shared

- An icon button inside the right end of the field.
- Useful once the field has a value.
- As an icon alone, it needs an accessible name.

## Differences

| Label | Clear | Show Password |
| --- | --- | --- |
| Does | Clears the value | Reveals the masked value |
| Value | Removed | Kept |
| Icon | X | An eye |
| After | Focus stays in the empty field | Pressing again hides it |
