# Mega Menu · 메가 메뉴

- Slug: `mega-menu` · Kind: component · Category: `navigation` (Navigation)
- Summary: A menu that opens into several columns.
- Summary (ko): 펼치면 여러 열이 나오는 메뉴

A mega menu opens a wide panel of sub-links in several columns from a top menu item. For sites with many pages, such as products and solutions, it shows the structure at once.

## When to use

- Company or shopping sites with many sub-pages.
- Sub-links can be grouped into columns by topic.
- A short description for each link would help.

## When not to use

- There are only a few sub-pages (a dropdown menu is enough).
- Small screens (use a hamburger menu).
- You'd open it on hover alone (it opens by accident and gets in the way).

## Accessibility

- Menu items are disclosure buttons with aria-expanded, without the ARIA menu role, so Tab moves through the links inside.
- Group columns as named sections.
- Esc closes it and returns focus to the item button.
- Clicking outside closes it.

## Alternatives

- [Navbar](navbar.md) — When there are no sub-menus.
- [Dropdown Menu](dropdown-menu.md) — When there are only a few choices.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/mega-menu)
