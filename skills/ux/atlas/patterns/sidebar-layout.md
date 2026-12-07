# Sidebar Layout · 사이드바 레이아웃

- Slug: `sidebar-layout` · Kind: component · Category: `layout` (Layout)
- Summary: Two columns: a menu and the content.
- Summary (ko): 메뉴와 본문 두 단

A sidebar layout puts the menu on the left and the content on the right. When space runs short, the menu moves to a row above the content.

## When to use

- Screens with many menu items, such as settings, admin tools, or documentation.
- The menu must always be visible.
- Services mainly used on wide screens.

## When not to use

- There are only a few menu items (use top navigation).
- Reading-focused content.
- Mobile-first services (use a bottom tab bar).

## Accessibility

- The menu is a named nav and the content a main landmark.
- Even when narrow, the DOM order stays menu then content, so the reading order is the same.
- The current menu item is marked with aria-current="page".
- A container query adapts it to the width of the area it sits in.

## Alternatives

- [Sidebar Navigation](sidebar-navigation.md) — How the menu itself is built.
- [Split View](split-view.md) — Separating a list and its details.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/sidebar-layout)
