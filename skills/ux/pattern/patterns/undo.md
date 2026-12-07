# Undo · 되돌리기

- Slug: `undo` · Kind: component · Category: `feedback` (Notifications and feedback)
- Summary: A notice that reverses an action such as delete.
- Summary (ko): 삭제 등 작업을 되돌리는 알림
- Compare: [Refresh / Undo](../comparisons/refresh-undo.md)

Undo applies an easy-to-regret action such as delete on screen first and gives a short window to take it back; only then is it final. It interrupts the flow less than asking for confirmation every time.

## When to use

- You delete items that are often removed and restored, such as emails, tasks, or files.
- Asking for confirmation every time would slow down repeated work.
- It's fine to delay applying the change on the server by a few seconds.

## When not to use

- The action can't be undone, such as a payment or deleting an account (use a confirmation dialog).
- The action notifies someone else right away (it can't be taken back once sent).
- Several steps are tangled together, making it hard to restore the exact state.

## Accessibility

- The snackbar has role="status", so it reads the result without moving focus.
- Hovering or focusing it stops the timer, so it doesn't disappear before people reach the undo button (WCAG 2.2.1).
- The time-left line is decorative, so it's aria-hidden and hidden with reduced motion.
- Allow undoing only one action at a time; a new action commits the previous one at once.

## Alternatives

- [Confirmation Dialog](confirmation-dialog.md) — Asking once more before something irreversible.
- [Toast](toast.md) — Briefly reporting a result that doesn't need undoing.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/undo)
