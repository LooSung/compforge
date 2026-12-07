# Progress Bar / Step Indicator

[Progress Bar](../patterns/progress-bar.md) vs [Step Indicator](../patterns/stepper.md) · Navigation and layout

- Decide: Are there named steps? — If not → Progress Bar; If so → Step Indicator
- Question (ko): 완료 비율을 보여줄까, 현재 단계를 보여줄까?

Showing a continuous share of completion versus showing the current one of several named steps.

- Try: Compare the progress of a photo upload with the current step of an order.

## Shared

- Shows how far a task has come.
- Shows what is left, helping users finish.
- Fills up or moves along as the task goes on.

## Differences

| Label | Progress Bar | Step Indicator |
| --- | --- | --- |
| Shows | The share completed | The name of the current step |
| Moves | Continuously | Step by step |
| Step names | None | Yes |
| Example | Uploading photos 70% | Cart → Payment → Done |
