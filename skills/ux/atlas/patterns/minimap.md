# Minimap · 캔버스 미니맵

- Slug: `minimap` · Kind: component · Category: `navigation` (Navigation)
- Summary: A corner overview of a large canvas with the part in view outlined.
- Summary (ko): 넓은 캔버스의 전체 모습과 지금 보는 영역을 구석에 표시

A minimap shows a small overview of a diagram, map or document larger than the screen, with a rectangle for the part currently in view. Dragging the rectangle moves the main view; zooming in makes the rectangle smaller.

## When to use

- The content is much larger than the screen, as with node diagrams, design canvases or game maps.
- People zoom in and easily lose track of where they are in the whole.
- Jumping to a far-away area in one move is common.

## When not to use

- The content is a document that only scrolls vertically (a table of contents or scroll progress is enough).
- The screen is small and the minimap would cover too much of the content.
- The whole content already fits on one screen.

## Accessibility

- Make the view rectangle a button whose name explains its use, such as "Visible area. Move with the arrow keys".
- Name the zoom buttons and disable them at the limits.
- The minimap's shapes are decorative; convey meaning through the main canvas's name and content.
- Let the arrow keys move the view as well as dragging.

## Alternatives

- [Table of Contents](table-of-contents.md) — Showing the current position in a long document and jumping within it.
- [Pinch to Zoom](pinch-to-zoom.md) — Zooming in and out with two fingers to look around.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/minimap)
