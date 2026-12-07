# Collapsible Panel · 접히는 패널

- Slug: `collapsible-panel` · Kind: component · Category: `disclosure` (Disclosure)
- Summary: A side area that folds to the side.
- Summary (ko): 옆으로 접히는 보조 영역

A collapsible panel folds a side area such as properties, filters, or comments into a narrow bar so the main content gets more room. A button on the bar opens it again any time.

## When to use

- A properties panel in an editor, or a filter panel beside a list.
- People often need the main content wide.
- People open and close the side area often.

## When not to use

- Small screens (open it as a drawer or bottom sheet).
- Main navigation (use a sidebar).
- Information people glance at and close (use a popover).

## Accessibility

- The toggle button has aria-expanded and aria-controls, and its name changes between "Collapse properties panel" and "Expand properties panel".
- Collapsed content is hidden, so it's skipped by Tab and screen readers.
- The panel is a named aside landmark.
- The width transition turns off with reduced motion.

## Alternatives

- [Drawer](drawer.md) — A panel opened over the screen.
- [Sidebar Navigation](sidebar-navigation.md) — The main menu.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/collapsible-panel)
