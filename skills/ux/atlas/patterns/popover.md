# Popover · 팝오버

- Slug: `popover` · Kind: component · Category: `overlay` (Overlays)
- Summary: A small panel with more information or actions next to a control.
- Summary (ko): 버튼 옆에 떠서 부가 정보나 간단한 조작을 담는 패널
- Compare: [Popover / Dropdown Menu](../comparisons/popover-dropdown-menu.md), [Tooltip / Popover](../comparisons/tooltip-popover.md)

A popover opens a small panel near its trigger with extra explanation, links, or simple controls, without leaving the current context. Unlike a modal, the page behind it stays usable.

## When to use

- You need a longer explanation, links, or buttons than a tooltip allows.
- People change a simple setting without leaving the screen.
- You show details about an element only when they're wanted.

## When not to use

- It's a decision that must be answered.
- You'd put a long form or scrolling content inside.
- It's a short label that should open on hover alone.

## Accessibility

- Set aria-expanded and aria-controls on the trigger to announce whether it's open.
- Move focus into the panel when it opens, and back to the trigger when Esc closes it.
- Clicking outside closes it, but the rest of the page stays usable.
- Give the panel role="dialog" and an accessible name tied to its title.

## Alternatives

- [Tooltip](tooltip.md) — A one-line, non-interactive explanation.
- [Modal Dialog](modal-dialog.md) — When a decision is required.
- [Accordion](accordion.md) — An explanation that should always sit in the page flow.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/popover)
