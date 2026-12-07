# Modal Dialog / Bottom Sheet

[Modal Dialog](../patterns/modal-dialog.md) vs [Bottom Sheet](../patterns/bottom-sheet.md) · Selection and components

- Decide: Does the user have to make a decision? — If a decision → Modal Dialog; If a choice of actions → Bottom Sheet
- Question (ko): 결정을 받을까, 빠른 행동을 제공할까?

Getting a decision in the middle of the screen versus offering quick actions from the bottom.

- Try: Ask to delete a delivery notice for good, or open its archive options.

## Shared

- Opens over the current screen.
- While open, it dims the screen behind and blocks it.
- Closes when done and returns to the screen behind.

## Differences

| Label | Modal Dialog | Bottom Sheet |
| --- | --- | --- |
| Position | The middle of the screen | Slides up from the bottom |
| Holds | A question that needs a decision, with buttons | Actions or options to pick right away |
| Suits | Desktop and mobile | Mostly mobile, within thumb reach |
| Example | Delete this notice? | Archive, Share, Report |
