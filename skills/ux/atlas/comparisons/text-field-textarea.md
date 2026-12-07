# Text Field / Textarea

[Text Field](../patterns/text-field.md) vs [Textarea](../patterns/textarea.md) · Input and forms

- Decide: Does the text need line breaks? — If not → Text Field; If so → Textarea
- Question (ko): 짧은 값을 받을까, 여러 줄 문장을 받을까?

Taking a short name or number versus taking paragraphs and line breaks.

- Try: Type the recipient's name and a multi-line delivery note.

## Shared

- The user types text in.
- Labels, helper text and error messages attach the same way.

## Differences

| Label | Text Field | Textarea |
| --- | --- | --- |
| Lines | One | Several |
| Enter key | Submits, or moves to the next field | Starts a new line |
| Height | Fixed | Grows with the text, or resizable |
| Example | Recipient name | Delivery note |
