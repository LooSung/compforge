# Dropdown / Picker

[Dropdown](../patterns/select.md) vs [Picker](../patterns/date-picker.md) · Navigation and layout

- Decide: Is a plain list of options enough? — If a list is enough → Dropdown; If browsing is needed → Picker
- Question (ko): 옵션 목록을 펼칠까, 전용 선택기를 열까?

Opening a short list of options versus using a dedicated chooser for things like dates and times.

- Try: Open a short list for simple options, and pick a date from the calendar.

## Shared

- Pressing it opens a chooser that closes on a choice.
- The user chooses from set values instead of typing.
- The chosen value shows on the button.

## Differences

| Label | Dropdown | Picker |
| --- | --- | --- |
| Opens | A list of options | A dedicated chooser, such as a calendar or time wheel |
| Suits | A few short options | Structured values, such as dates and times |
| Choosing | Pressing one item in the list | Moving between months and days |
| Example | Delivery note | Delivery date |
