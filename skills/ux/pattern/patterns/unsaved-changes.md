# Unsaved Changes Warning · 저장하지 않은 변경 경고

- Slug: `unsaved-changes` · Kind: component · Category: `risky-actions` (Risky actions and undo)
- Summary: Asking before leaving only when something changed.
- Summary (ko): 바꾼 내용이 있을 때만 나가기 전에 묻기

An unsaved changes warning asks only when people try to leave without saving changes. Save and leave, Leave without saving, and Keep editing are named by their result, and when nothing changed it leaves without asking.

## When to use

- Editing screens without autosave.
- There's enough input that losing it would hurt.
- People can easily leave with Back.

## When not to use

- Screens with autosave (use an autosave indicator).
- You'd ask every time even when nothing changed.
- Buttons such as Yes and No that don't reveal the result.

## Accessibility

- It opens with role="alertdialog" and aria-modal, tying in the title and body.
- Initial focus goes to the safest option, Keep editing.
- Esc closes it as Keep editing.

## Alternatives

- [Autosave Indicator](autosave-indicator.md) — Saving is handled automatically.
- [Confirmation Dialog](confirmation-dialog.md) — An ordinary confirmation window.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/unsaved-changes)
