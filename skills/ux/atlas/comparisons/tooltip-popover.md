# Tooltip / Popover

[Tooltip](../patterns/tooltip.md) vs [Popover](../patterns/popover.md) · Notifications and overlays

- Decide: Is there anything to press inside it? — If not → Tooltip; If so → Popover
- Question (ko): 짧은 설명만 띄울까, 버튼과 옵션을 넣을까?

A short supporting hint versus a panel that can hold links and buttons.

- Try: Read how the estimated delivery date is worked out, or change its options.

## Shared

- A small window opens next to its trigger.
- Shows extra content without leaving the page.
- Sits on a side that does not cover the trigger.

## Differences

| Label | Tooltip | Popover |
| --- | --- | --- |
| Opens on | Hover or focus | Press |
| Holds | One short line of text | Links, buttons and inputs |
| Closes | When hover or focus leaves | Close, an outside press, or Esc |
| Example | How the delivery date is estimated | Delivery date options |
