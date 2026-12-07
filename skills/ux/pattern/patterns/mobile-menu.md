# Mobile Menu · 햄버거 메뉴

- Slug: `mobile-menu` · Kind: component · Category: `navigation` (Navigation)
- Summary: A menu folded away on small screens.
- Summary (ko): 작은 화면에서 접어 둔 메뉴

A mobile menu folds the site menu into one button on small screens and opens it when pressed. The screen stays roomy while every menu item stays reachable.

## When to use

- The top menu overflows on small screens.
- There are many secondary pages people rarely use.
- The mobile version of a website.

## When not to use

- Main screens people visit often (keep them visible in a bottom tab bar).
- There are only two or three menu items (just show them).
- Wide screens.

## Accessibility

- The button's name changes between "Open menu" and "Close menu", with aria-expanded and aria-controls.
- Opening moves focus to the first link; closing with Esc or by choosing a link returns it to the button.
- The menu is a named nav landmark.
- The current page is announced with aria-current="page".

## Alternatives

- [Bottom Tab Bar](bottom-tab-bar.md) — Keeping main screens always visible.
- [Drawer](drawer.md) — Sliding the menu in from the side.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/mobile-menu)
