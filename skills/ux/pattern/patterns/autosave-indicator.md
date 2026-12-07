# Autosave Indicator · 자동 저장 표시

- Slug: `autosave-indicator` · Kind: component · Category: `risky-actions` (Risky actions and undo)
- Summary: Saying the save status in one line instead of a save button.
- Summary (ko): 저장 버튼 대신 저장 상태를 한 줄로 알려 주기
- Compare: [Save Draft / Publish](../comparisons/save-draft-publish.md)

An autosave indicator shows in one line beside the editor whether the content is saved. It says saving while people type and just saved when done, and if the connection drops it says the work is saved on this device only, so people don't have to wonder whether they can leave.

## When to use

- Editors that save as people type.
- You want to remove the save button.
- The connection may drop often.

## When not to use

- Forms that apply only on submit.
- Saving takes long enough to need progress (use a progress bar).
- You'd report a failed save only with this one line.

## Accessibility

- It's role="status", so state changes are read quietly.
- The state is written out along with the dot's color.
- The blinking stops with reduced motion.

## Alternatives

- [Unsaved Changes Warning](unsaved-changes.md) — No autosave, so people must be asked before leaving.
- [Toast](toast.md) — Briefly reporting the save result.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/autosave-indicator)
