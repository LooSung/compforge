# Chip / Badge

[Chip](../patterns/filter-chip.md) vs [Badge](../patterns/badge.md) · Selection and components

- Decide: Does the user press it to change something? — If pressed → Chip; If only read → Badge
- Question (ko): 조건을 선택할까, 상태를 표시할까?

Conditions or attributes people can select and remove versus a mark that reads a state or count.

- Try: Pick delivery conditions with chips, and read the unread count on the badge.

## Shared

- A small rounded box holds a few words.
- Sits next to another element, or several sit in a row.
- Adds information in little space.

## Differences

| Label | Chip | Badge |
| --- | --- | --- |
| Pressable | Pressed to select or remove | Read only, not pressed |
| Shows | A condition the user chose | A status or a count |
| Changes when | The user presses it | The data changes |
| Example | Free delivery, Arrives today | 3 new |
