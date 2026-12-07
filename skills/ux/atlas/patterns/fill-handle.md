# Fill Handle · 채우기 핸들

- Slug: `fill-handle` · Kind: component · Category: `list-table` (Lists and tables)
- Summary: Dragging the corner of a selection to continue its values.
- Summary (ko): 선택 범위 모서리를 끌어 이어지는 값을 채우기

A fill handle sits on the corner of the selected cells; dragging it continues the selection's pattern into the next cells. While dragging, the range and the values to be filled are previewed faintly, and releasing writes them.

## Origin

In spreadsheets such as Excel, the small square at the bottom-right of a selection is called the fill handle; selecting 2 and 4 and dragging it continues with 6, 8, 10.

## When to use

- Values that grow by a fixed step, such as weeks, months or numbers, go into many cells.
- The same value is copied into several cells of a table.
- The table is edited more than it is filled from scratch.

## When not to use

- Every cell holds an unrelated value, so there is no pattern to continue.
- The table is read-only (use a data table).
- Small touch screens, where a tiny handle is hard to drag, are the main context.

## Accessibility

- Make the handle a named button ("Fill handle"): arrow keys resize the range, Enter fills and Escape cancels.
- Mark the preview range with more than colour, such as a dashed border and faint values.
- Announce the result ("Filled 6, 8, 10 in 3 cells") with role="status".
- Keep keyboard focus on the handle when it moves to the new last cell after filling.

## Alternatives

- [Data Table](data-table.md) — A table for reading and sorting values.
- [Inline Edit](inline-edit.md) — Editing one cell in place at a time.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/fill-handle)
