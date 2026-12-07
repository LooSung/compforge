# Character Counter / Max Length

[Character Counter](../patterns/character-counter.md) vs [Max Length](../patterns/max-length.md) · Input and forms

- Decide: Must input stop at the limit? — If a warning is enough → Character Counter; If it must stop → Max Length
- Question (ko): 현재 길이를 보여줄까, 입력을 딱 잘라 막을까?

Telling the current length versus enforcing the allowed length.

- Try: Type something long into both fields and see what's different.

## Shared

- Both deal with how long the input can be.
- Sit close to the field.

## Differences

| Label | Character Counter | Max Length |
| --- | --- | --- |
| Does | Shows the current length | Stops input past a set length |
| Past the limit | Says so and lets the user trim | Nothing more is typed |
| Visible | A number such as 12/100 | Possibly nothing |
| Together | Works without a limit | Needs a counter so users know why typing stops |
