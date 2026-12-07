# Completed Task Strikethrough · 할 일 줄긋기

- Slug: `completed-task-strikethrough` · Kind: component · Category: `completion` (Completion and rewards)
- Summary: Striking through a checked task.
- Summary (ko): 체크한 할 일에 줄을 긋기

When a task is checked, a line draws across its text from the left and it turns gray. The checkbox holds the real state; the line is a visual that adds the feeling of being done.

## When to use

- Lists you cross off one by one, such as tasks or shopping.
- Finished items stay in the list for a while.
- The progress count shows alongside.

## When not to use

- Finished items must leave the list at once.
- Places where deleting and completing could be confused.
- It would fade content that must be read.

## Accessibility

- The checkbox itself conveys the completed state to screen readers.
- The line is decorative, so it's aria-hidden.
- Gray text still keeps contrast with the background.
- With reduced motion, the line draws instantly.

## Alternatives

- [Checkbox](checkbox.md) — Selecting without a completion mark.
- [Setup Checklist](setup-checklist.md) — First tasks with progress.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/completed-task-strikethrough)
