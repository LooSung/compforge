# Split View · 분할 보기

- Slug: `split-view` · Kind: component · Category: `layout` (Layout)
- Summary: A list and its details side by side.
- Summary (ko): 목록과 상세를 나란히

A split view puts a list and its details side by side on wide screens and shows one at a time on narrow ones. It responds to the width of its own area (a container query), not the window.

## When to use

- Screens where people pick from a list and look closer, such as email, messaging, or settings.
- People move quickly from item to item.
- Tablets and desktops.

## When not to use

- The details are very long and need focus (use a separate screen).
- There are only a few items in the list.
- Services used only on mobile (move from list to detail).

## Accessibility

- On narrow screens, the hidden side uses display: none, so it's also skipped by the keyboard and assistive technology.
- The detail has a button back to the list.
- The chosen item is marked with aria-current.
- Because it uses a container query, it follows the same rules when placed inside a panel.

## Alternatives

- [Sidebar Layout](sidebar-layout.md) — Separating a menu from the content.
- [Back Navigation](back-navigation.md) — Returning to the list on narrow screens.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/split-view)
