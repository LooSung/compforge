# Bulk Actions · 일괄 작업

- Slug: `bulk-actions` · Kind: component · Category: `risky-actions` (Risky actions and undo)
- Summary: Acting on several items at once while showing how many are selected.
- Summary (ko): 고른 개수를 보여 주며 여러 항목을 한 번에 처리

Bulk actions show an action bar with the number selected once items in a list are chosen. Even large actions such as delete report how many were handled, with undo right beside, so they can run without asking first.

## When to use

- The same action applies to many items, such as emails or files.
- The number chosen decides the result.
- The action can be undone afterward.

## When not to use

- Lists handled one item at a time.
- Irreversible bulk deletion without confirmation.
- The selection scrolls off screen and can't be seen.

## Accessibility

- The action bar is role="toolbar" and reads the number chosen via aria-live.
- With nothing chosen, the bar is hidden so no unusable buttons remain.
- The result and undo button sit inside role="status".

## Alternatives

- [Undo](undo.md) — Undoing right after the action.
- [Swipe to Delete](swipe-to-delete.md) — Swiping one item to delete it.
- [Checkbox](checkbox.md) — The basic form of the selection boxes.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/bulk-actions)
