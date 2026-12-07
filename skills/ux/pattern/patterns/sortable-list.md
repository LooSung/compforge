# Sortable List · 순서 바꾸기 목록

- Slug: `sortable-list` · Kind: component · Category: `list-table` (Lists and tables)
- Summary: Dragging to reorder.
- Summary (ko): 끌어서 순서 바꾸기

A sortable list changes the order of items by dragging a handle. With a keyboard, people focus the handle and move it with the up and down arrows, and the new position is announced.

## When to use

- Task priorities, menu order, or playlists.
- People need to set the order themselves.
- There are a few dozen items or fewer.

## When not to use

- The sort order is fixed by a criterion (use data table sorting).
- There are very many items (use buttons such as Move to top).
- Moving to another list (use a kanban board).

## Accessibility

- The handle is a named button and moves one place with ↑/↓.
- After a move, announce the new position with role="status", such as "1st of 4".
- Focus stays on the moved item's handle.
- It's an ol list, so the order is read along with it.

## Alternatives

- [Kanban Board](kanban-board.md) — Moving to a list with a different status.
- [Data Table](data-table.md) — Sorting automatically by a criterion.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/sortable-list)
