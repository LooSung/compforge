# Number Stepper / Slider

[Number Stepper](../patterns/number-stepper.md) vs [Slider](../patterns/slider.md) · Selection and components

- Decide: Does the exact value matter? — If it must be exact → Number Stepper; If roughly and quickly → Slider
- Question (ko): 정확한 단위로 조절할까, 범위에서 빠르게 고를까?

Adjusting precisely in fixed steps versus picking a value in a range quickly.

- Try: Set the quantity precisely one at a time, and the price cap quickly within a range.

## Shared

- Adjusts a number.
- Has a minimum and a maximum.
- Shows the current value alongside.

## Differences

| Label | Number Stepper | Slider |
| --- | --- | --- |
| How | One step at a time with − and + | Dragging a handle along a range |
| Precision | An exact value | A rough value, quickly |
| Suits | Small ranges | Wide ranges |
| Example | Item quantity | Price limit |
