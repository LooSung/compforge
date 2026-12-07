# Non-modal Popup / Modal Dialog

[Non-modal Popup](../patterns/popup.md) vs [Modal Dialog](../patterns/modal-dialog.md) · Notifications and overlays

- Decide: Must the page behind be blocked? — If not → Non-modal Popup; If so → Modal Dialog
- Question (ko): 뒤 화면을 계속 쓸까, 응답 전까지 막아둘까?

A small window that lets people keep using the page versus one that blocks the background until they respond. What "popup" covers depends on context.

- Try: With the same coupon notice open, press the add button behind it.

## Shared

- Appears as a small window over the page.
- Can be closed with a close button.
- Holds content about the current screen.

## Differences

| Label | Non-modal Popup | Modal Dialog |
| --- | --- | --- |
| Page behind | Still usable | Blocked until the user responds |
| Background | Unchanged | Dimmed |
| Focus | Stays on the page | Trapped in the window |
| Example | Coupon notice | Payment confirmation |
