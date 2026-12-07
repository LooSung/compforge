# Hold to Confirm · 길게 눌러 확인

- Slug: `hold-to-confirm` · Kind: component · Category: `button` (Buttons and states)
- Summary: Press and hold to prevent mistakes.
- Summary (ko): 실수 방지를 위해 꾹 누르기

Hold to confirm runs an action that can't be undone, such as delete, only after the button is held for a moment. The button fills while held, and letting go early cancels it.

## When to use

- Irreversible deletions or resets.
- A confirmation dialog would break the flow.
- Mobile screens where accidental presses are easy.

## When not to use

- Actions that can be undone (use undo).
- Many people find holding difficult (use a confirmation dialog).
- Frequent actions (people would wait every time).

## Accessibility

- Holding Space or Enter works as well as the pointer.
- Explain how to use it ("Hold for 1.5 seconds to delete") with aria-describedby.
- Letting go cancels at once, and the fill indicator still shows the state with reduced motion.
- Announce the result with role="status".

## Alternatives

- [Confirmation Dialog](confirmation-dialog.md) — The usual way to ask once more.
- [Undo](undo.md) — Running first and giving a moment to take it back.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/hold-to-confirm)
