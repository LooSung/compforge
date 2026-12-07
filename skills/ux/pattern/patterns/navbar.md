# Navbar · 상단 내비게이션

- Slug: `navbar` · Kind: component · Category: `navigation` (Navigation)
- Summary: The menu for the whole site.
- Summary (ko): 사이트 전체 메뉴
- Compare: [Top Bar / Bottom Tab Bar](../comparisons/top-bar-bottom-tab-bar.md)

A navbar is the site menu in the same place at the top of every page: a logo, a few main links, and a key action on the right. It marks the page people are on.

## When to use

- The website has about five main pages.
- People need to jump to another section from any page.
- A key action such as Sign in or Get started should always be visible.

## When not to use

- There are many menu items and deep levels (use a sidebar or a mega menu).
- On small screens (fold it into a hamburger menu).
- You're switching between an app's main screens (use a bottom tab bar).

## Accessibility

- Name the nav landmark ("Main menu") to tell it apart from other navigation.
- Mark the current page with aria-current="page" and an underline, not color alone.
- Links are real a elements, so default behavior such as opening in a new tab works.
- The keyboard focus ring is visible.

## Alternatives

- [Sidebar Navigation](sidebar-navigation.md) — Apps with many menu items.
- [Mobile Menu](mobile-menu.md) — Small screens.
- [Mega Menu](mega-menu.md) — Many sub-pages.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/navbar)
