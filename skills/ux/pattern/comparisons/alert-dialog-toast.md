# Alert Dialog / Toast

[Alert Dialog](../patterns/alert-dialog.md) vs [Toast](../patterns/toast.md) · Notifications and overlays

- Decide: Must the user read it before going on? — If so → Alert Dialog; If it can be missed → Toast
- Question (ko): 흐름을 멈추고 확인받을까, 방해 없이 스쳐 알릴까?

A message that needs confirming versus a short one that lets people carry on.

- Try: Compare a notice you must confirm to move on with one that doesn't break the flow.

## Shared

- Tells the user something.
- In a few words.
- Appears over the screen.

## Differences

| Label | Alert Dialog | Toast |
| --- | --- | --- |
| Flow | Stops and waits | Carries on |
| Closes | When OK is pressed | By itself after a moment |
| Position | The middle of the screen | The bottom or top of the screen |
| Example | Payment failed | Coupon added |
