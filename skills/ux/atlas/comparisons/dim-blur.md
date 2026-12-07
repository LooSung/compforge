# Dim / Blur

[Dim](../patterns/dim.md) vs [Blur](../patterns/blur.md) · Notifications and overlays

- Decide: Should the background be hard to make out? — If it may show → Dim; If it should be hidden → Blur
- Question (ko): 배경을 어둡게 눌러둘까, 흐리게 처리할까?

Lowering the background's brightness versus lowering its sharpness.

- Try: Open the same window and compare how the background is covered.

## Shared

- Covers the background behind a modal or sheet.
- Draws attention to the window in front.
- The background content itself does not change.

## Differences

| Label | Dim | Blur |
| --- | --- | --- |
| Changes | Brightness | Sharpness |
| Background | Shapes and text still show | Blurred, hard to make out |
| Cost | Light | Can be heavy on some devices |
| Example | Behind a delete confirmation | Behind a control centre |
