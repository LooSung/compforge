# Sidebar Navigation · 사이드바

- Slug: `sidebar-navigation` · Kind: component · Category: `navigation` (Navigation)
- Summary: A menu fixed to the left side.
- Summary (ko): 왼쪽에 고정된 메뉴

Sidebar navigation keeps a vertical menu fixed on the left. Many items stay visible at once, and related items fold into groups. It's common in admin tools and work apps.

## When to use

- Apps or admin tools with many menu items.
- People move between sections often.
- Sub-menus need to be grouped.

## When not to use

- A website with only a few menu items (use top navigation).
- Small screens (use a hamburger menu or bottom tab bar).
- Reading-focused content pages.

## Accessibility

- Group titles are buttons with aria-expanded, so sub-menus open and close.
- The group containing the current page starts open.
- Mark the current page with aria-current="page" and a filled background.
- Name the nav to tell it apart from other navigation.

## Alternatives

- [Navbar](navbar.md) — When there are few menu items.
- [Tree View](tree-view.md) — Deeply nested structures, like files.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/sidebar-navigation)
