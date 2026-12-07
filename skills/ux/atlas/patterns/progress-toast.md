# Progress Toast · 진행 알림

- Slug: `progress-toast` · Kind: component · Category: `feedback` (Notifications and feedback)
- Summary: A progress notice for a long-running task.
- Summary (ko): 오래 걸리는 작업의 진행 알림

A progress toast shows a long task such as an upload or export in a corner of the screen. People can follow the progress, keep working, and cancel if needed.

## When to use

- The task takes more than a few seconds, such as an upload or export.
- People may use other screens until it finishes.
- It must be possible to cancel while in progress.

## When not to use

- The task finishes within a second (a spinner or button state is enough).
- Other actions must be blocked until it finishes.
- The progress can't be known (use a spinner).

## Accessibility

- The message sits in role="status", so start, completion, and cancellation are read politely.
- The bar has role="progressbar" and announces its current value with aria-valuenow.
- The cancel button shows only while in progress and turns into the result message when done.
- With reduced motion, the bar changes instantly without a transition.

## Alternatives

- [Progress Bar](progress-bar.md) — Showing progress within the task's own screen.
- [Toast](toast.md) — Only briefly reporting the finished result.
- [Spinner](spinner.md) — When progress can't be known.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/progress-toast)
