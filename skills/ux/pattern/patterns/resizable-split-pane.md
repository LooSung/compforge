# Resizable Split Pane · 크기 조절 패널

- Slug: `resizable-split-pane` · Kind: component · Category: `layout` (Layout)
- Summary: Dragging or using arrow keys on a divider to resize two panes.
- Summary (ko): 구분선을 끌거나 방향키로 두 패널의 너비 비율을 직접 조절하는 분할 레이아웃

Resizable split pane places an accessible separator between adjacent panels so users can rebalance widths within safe minimum and maximum bounds.

## When to use

- Workspaces like IDEs, email clients, or document editors where users rebalance pane widths to fit their task.
- When long file names or previews occasionally need wider side panels without permanently crowding the workspace.
- Flexible split layouts with enforced minimum and maximum widths so neither pane breaks.

## When not to use

- Standard content pages where a fixed layout ratio already works well.
- Narrow mobile viewports where dragging a divider is awkward (switch screens instead).

## Accessibility

- Give the divider role="separator", tabIndex={0}, aria-orientation, and aria-valuemin/max/valuenow.
- Allow keyboard resizing with Arrow keys in addition to pointer dragging.
- Clamp minimum and maximum widths so neither pane becomes unreadable.

## Alternatives

- [Split View](split-view.md) — Fixed-ratio master-detail layout without manual resizing.
- [Sidebar Navigation](sidebar-navigation.md) — Collapsing and expanding a navigation sidebar is enough.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/resizable-split-pane)
