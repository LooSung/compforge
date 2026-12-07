# Feature Dot · 새 기능 점

- Slug: `feature-dot` · Kind: component · Category: `indicator` (Indicators)
- Summary: A dot on a newly added menu item.
- Summary (ko): 새로 생긴 메뉴에 붙는 점

A feature dot draws attention to a new menu item and disappears once it's opened. A dot that stays after it's been seen means nothing, so whether it was opened is remembered.

## When to use

- You announce a newly added menu item or feature.
- You draw attention lightly without explanation.
- Seeing it once is enough.

## When not to use

- You'd put it on several menu items at once (people won't know where to look first).
- A count is needed (use a badge).
- A detailed explanation is needed (use a feature introduction or a coach mark).

## Accessibility

- The dot is decorative, and visually hidden "new" text is read after the menu name.
- It disappears once the menu is opened, and that fact is saved so it doesn't come back.
- However small the dot, the whole menu item is the pressable area.
- The current menu item is marked separately with aria-current.

## Alternatives

- [Badge](badge.md) — Showing a count.
- [Unread Indicator](unread-indicator.md) — New items in a list.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/feature-dot)
