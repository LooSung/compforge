# Marquee Selection · 영역 드래그 선택

- Slug: `marquee-selection` · Kind: component · Category: `list-table` (Lists and tables)
- Summary: Dragging a box from empty space to select everything it touches.
- Summary (ko): 빈 곳에서 사각형을 끌어 그 안의 항목을 한 번에 선택

Marquee selection lets people drag a box from empty space among files or photos; every item the box touches is selected. As the box grows or shrinks, items crossing its edge are selected or released and the count follows.

## Origin

The name comes from the rectangular selection tool in image editors: the moving dashed border looks like the chasing lights around a theatre marquee.

## When to use

- Items sit in a grid or freely placed, as in file browsers, photo lists or design canvases.
- Several neighbouring items are picked at once to move or delete.
- People use a mouse or trackpad that allows precise dragging.

## When not to use

- Items are in a single column where checkboxes are quicker (use a selectable table).
- Touch is the main input and dragging collides with scrolling.
- Dragging an item to move it starts from the same place and would be confused with selecting.

## Accessibility

- Do not rely on dragging alone: make each item a button (aria-pressed) that click or Space selects.
- Support Ctrl/⌘+A to select all and Escape to clear.
- Announce the selected count with role="status" so changes while the box moves are read out.
- The selection box is decorative: hide it with aria-hidden and turn off its pointer events.

## Alternatives

- [Selectable Table](selectable-table.md) — Picking several rows with a checkbox each.
- [Drag and Drop](drag-and-drop.md) — Dragging chosen items somewhere else.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/marquee-selection)
