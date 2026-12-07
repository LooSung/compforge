# Lightbox / Modal Dialog

[Lightbox](../patterns/lightbox.md) vs [Modal Dialog](../patterns/modal-dialog.md) · Notifications and overlays

- Decide: Does the user have to answer? — If they only look → Lightbox; If they must answer → Modal Dialog
- Question (ko): 크게 보여 주려는 건가요, 답을 받으려는 건가요?

Showing a photo large and paging through others versus asking a question that must be answered to close.

- Try: Page through review photos at full size, then pick a reason in the report dialog.

## Shared

- Both open on top of the current screen.
- Both return to where you were when closed.

## Differences

| Label | Lightbox | Modal Dialog |
| --- | --- | --- |
| Purpose | View photos or video | Answer a question |
| Backdrop | Dark, hides the page | Dimmed overlay |
| Closing | Any time, even outside | Answer or cancel |
| Example | Review photos, product images | Choosing a report reason |
