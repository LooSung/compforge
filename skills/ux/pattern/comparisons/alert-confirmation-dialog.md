# Alert / Confirmation Dialog

[Alert](../patterns/alert-dialog.md) vs [Confirmation Dialog](../patterns/confirmation-dialog.md) · Notifications and overlays

- Decide: Is there a choice to make? — If not → Alert; If so → Confirmation Dialog
- Question (ko): 확인만 받을까, 진행 여부를 고르게 할까?

Making sure people notice and acknowledge something versus asking them to proceed or cancel.

- Try: Compare a notice you only acknowledge with a question about whether to proceed.

## Shared

- Opens as a modal in the middle and stops the flow.
- The screen behind is blocked until the user responds.
- Holds a short title and description.

## Differences

| Label | Alert | Confirmation Dialog |
| --- | --- | --- |
| Buttons | One OK | Cancel and a confirm action |
| Gets | Acknowledgement | A decision to go on or not |
| After | The flow carries on | Depends on the choice |
| Example | Your session has expired | Delete this notice? |
