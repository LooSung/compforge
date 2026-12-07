# Grip ⠿ · 그립

- Slug: `grip` · Kind: concept · Category: `icon-names` (Icon names)
- Summary: Six dots for dragging to move.
- Summary (ko): 점 여섯 개, 끌어서 옮기기

The grip is a handle of six dots in two rows that means the item can be grabbed and dragged to reorder. It sits at the left of a row, keeping the grab area to the handle so the rest of the row can be pressed as usual.

## When to use

- Lists you reorder, such as tasks or playlists.
- Rearranging cards or widgets.
- Clearly showing where to drag.

## When not to use

- Lists where order means nothing.
- Dragging is the only way, with no keyboard alternative.
- The whole row drags and the handle is merely decorative.

## Accessibility

- The handle is a button, and the up and down arrows change the order.
- The button name includes the item and how to operate it.
- Announce the result of a move with role=status.
- The row being dragged is marked by a border color.

## Alternatives

- [Drag and Drop](drag-and-drop.md) — Moving to another area.
- [Sortable List](sortable-list.md) — The full pattern for reordering a list.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/grip)
