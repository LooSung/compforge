# Helper Text / Error Message

[Helper Text](../patterns/helper-text.md) vs [Error Message](../patterns/inline-validation.md) · Input and forms

- Decide: Is something wrong with the input? — If not yet → Helper Text; If so → Error Message
- Question (ko): 입력 전에 규칙을 알릴까, 고칠 점을 알릴까?

Explaining the rules before input versus saying what to fix before submitting.

- Try: Compare the rules shown before typing with the error after changing to a short password.

## Shared

- A short text right below the field.
- Linked to the field so screen readers read them together.
- Helps the user fill the field in correctly.

## Differences

| Label | Helper Text | Error Message |
| --- | --- | --- |
| Shows | From the start | After a mistake |
| Says | The rule for the field | What to fix |
| Colour | A quiet colour, such as grey | Red, with an icon |
| Example | Use at least 8 characters | The password is too short |
