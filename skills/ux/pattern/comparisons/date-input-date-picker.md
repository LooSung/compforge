# Date Input / Date Picker

[Date Input](../patterns/date-input.md) vs [Date Picker](../patterns/date-picker.md) · Input and forms

- Decide: Does the user already know the date? — If so → Date Input; If they pick from a calendar → Date Picker
- Question (ko): 아는 날짜를 바로 칠까, 달력에서 고를까?

Typing a date you already know versus browsing the dates you can choose.

- Try: Type a date you know, and pick the delivery date from the calendar.

## Shared

- Takes a date.
- Stores the value in a set format.
- Must block or flag dates that cannot be chosen.

## Differences

| Label | Date Input | Date Picker |
| --- | --- | --- |
| Entry | Typed on the keyboard | Pressed on a calendar |
| Suits | Dates already known, such as a birthday | Dates to pick, such as delivery |
| Weekday | Hard to see | Easy to see |
| Example | Date of birth | Preferred delivery date |
