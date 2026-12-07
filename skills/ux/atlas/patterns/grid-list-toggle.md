# Grid / List Toggle · 보기 전환

- Slug: `grid-list-toggle` · Kind: component · Category: `list-table` (Lists and tables)
- Summary: Switch the same items between a grid and a list.
- Summary (ko): 같은 목록을 격자와 줄 목록으로 바꿔 보기

A grid / list toggle shows the same items either as a grid with large pictures or as a list with one row of details each. Two icon buttons above the list switch between them.

## When to use

- Lists people browse by picture as well as by name, such as products, files or photos.
- Skimming and comparing in detail call for different views.
- The same person switches views depending on the task.

## When not to use

- One view is enough (do not add choices for their own sake).
- The views show such different information that they no longer feel like one list.
- Narrow screens where the grid fits only one item per row.

## Accessibility

- Name each icon button, such as "Show as grid", and mark the current view with aria-pressed.
- Switching views keeps the item order and the focus order.
- Remember the chosen view and open with it next time.

## Alternatives

- [Segmented Control](segmented-control.md) — Choosing a condition other than the view.
- [List](list.md) — One view is enough.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/grid-list-toggle)
