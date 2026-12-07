# Trash · 휴지통

- Slug: `trash` · Kind: component · Category: `risky-actions` (Risky actions and undo)
- Summary: A place where deleted items can be restored for a set time.
- Summary (ko): 지운 항목을 정해진 기간 동안 되살릴 수 있는 곳
- Compare: [Archive / Delete](../comparisons/archive-delete.md)

Trash holds deleted items for a set period instead of removing them at once. Each item shows the days until permanent deletion, items about to go are also marked with color, and Restore puts an item back where it was in one step.

## When to use

- You want to delete immediately without asking.
- People should be able to find things they deleted by mistake later.
- Data with a fixed retention period.

## When not to use

- Data that must be erased right away, such as personal information.
- Items never restored, such as temporary files.
- You'd empty it quietly without saying how long is left.

## Accessibility

- Restore button names include the item name, so it's clear which row they belong to.
- The days left are written out along with the color.
- The restore result is read with role="status".

## Alternatives

- [Undo](undo.md) — Undoing only right after deleting.
- [Type to Confirm](type-to-confirm.md) — Confirming irreversible deletion.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/trash)
