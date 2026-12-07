# Badge · 배지

- Slug: `badge` · Kind: component · Category: `indicator` (Indicators)
- Summary: A count of new notifications.
- Summary (ko): 새 알림 개수
- Compare: [Badge / Notification Dot](../comparisons/badge-notification-dot.md), [Chip / Badge](../comparisons/chip-badge.md)

A badge puts a small number on an icon to show new notifications or items in a cart. Large numbers shorten to "99+", and the badge disappears when there's nothing to count.

## When to use

- Places where a count prompts action, such as a cart or notifications.
- A short signal on top of an icon button.
- The count changes often.

## When not to use

- The count doesn't matter, only that something is new (use a notification dot).
- You're showing a state (use a status dot).
- You'd put one on every menu item until none stands out.

## Accessibility

- The badge is decorative, so it's aria-hidden, and the count goes in the button name ("Cart, 3 items").
- Don't render it at zero.
- Large numbers shorten to "99+" so they don't cover the button.
- A white border keeps it distinct where it overlaps the icon.

## Alternatives

- [Notification Dot](notification-dot.md) — Signaling news without a count.
- [Unread Indicator](unread-indicator.md) — Marking new items in a list one by one.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/badge)
