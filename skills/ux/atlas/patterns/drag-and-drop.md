# Drag and Drop · 드래그 앤 드롭

- Slug: `drag-and-drop` · Kind: component · Category: `gesture` (Gestures)
- Summary: Dragging an item and dropping it somewhere else.
- Summary (ko): 항목을 끌어 다른 곳에 놓기

Drag and drop changes a card's state by dropping it in another column. Valid drop targets are highlighted during the drag, and each card has a move button that does the same, so dragging is never the only way.

## When to use

- States are shown as columns, as on a kanban board.
- Files are moved into folders or an upload area.
- Spatial position carries meaning.

## When not to use

- Only the order changes (use a sortable list).
- There are many destinations and dragging distances are long (use a move menu).
- It often clashes with scrolling on touch screens.

## Accessibility

- Each card has a move button, so keyboard and switch users can do the same (WCAG 2.5.7).
- Read the result of a move (Design review → Done) with role=status.
- Drop columns are named sections, so their positions can be told apart.
- Highlights use two cues: color and a dashed border.

## Alternatives

- [Sortable List](sortable-list.md) — Only reordering within the same list.
- [File Upload](file-upload.md) — Dragging and dropping files.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/drag-and-drop)
