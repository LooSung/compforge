# Slide to Unlock · 밀어서 잠금 해제

- Slug: `slide-to-unlock` · Kind: component · Category: `gesture` (Gestures)
- Summary: Confirming by sliding all the way to the end.
- Summary (ko): 끝까지 밀어야 실행되는 확인

Slide to unlock runs only after the handle is slid to the end of its track. Early phone lock screens used it to prevent accidental taps in a pocket. Released before the end, the handle returns to the start.

## When to use

- Confirmations where an accidental press would be costly, such as paying or departing.
- Situations with frequent unintended touches, such as in a pocket.
- A clearer statement of intent than one tap is needed.

## When not to use

- Frequent, ordinary actions (it only adds hassle).
- Without an alternative, when you must consider people who find precise dragging hard.
- Submitting desktop forms.

## Accessibility

- A native range input underneath lets the arrow keys and End unlock it too.
- A label names what's being unlocked.
- The track shows an outline when it has focus.
- The return animation turns off with reduced motion.

## Alternatives

- [Confirmation Dialog](confirmation-dialog.md) — Asking once more before running.
- [Hold to Confirm](hold-to-confirm.md) — Running only while held.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/slide-to-unlock)
