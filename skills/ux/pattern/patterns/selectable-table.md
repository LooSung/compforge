# Selectable Table · 선택 테이블

- Slug: `selectable-table` · Kind: component · Category: `list-table` (Lists and tables)
- Summary: Choosing several rows and acting on them at once.
- Summary (ko): 여러 행을 골라 한 번에 처리

A selectable table puts a checkbox on each row so people can choose several and archive or delete them at once. Once rows are chosen, the count and the action buttons appear above.

## When to use

- Lists acted on several at a time, such as orders, emails, or files.
- The same action must be repeated.
- Select all is needed.

## When not to use

- Only one item is handled at a time (put a button on each row).
- Very many rows on mobile (use a long-press selection mode).
- Irreversible bulk deletion (use with a confirmation dialog).

## Accessibility

- Checkbox names point to the row, such as "Select A-1021".
- Select all becomes indeterminate when only some rows are chosen.
- The selection bar is aria-live, so it announces changes in the count.
- Selected rows are marked with aria-selected and a background color.

## Alternatives

- [Data Table](data-table.md) — Only viewing and sorting.
- [Confirmation Dialog](confirmation-dialog.md) — Asking once more before a bulk delete.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/selectable-table)
