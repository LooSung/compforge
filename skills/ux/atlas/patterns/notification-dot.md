# Notification Dot · 알림 점

- Slug: `notification-dot` · Kind: component · Category: `indicator` (Indicators)
- Summary: A dot saying there is something new.
- Summary (ko): 새 알림이 있다는 점
- Compare: [Badge / Notification Dot](../comparisons/badge-notification-dot.md)

A notification dot puts a small dot on an icon to say that something new arrived. It shows no count, and it disappears once the notifications are opened.

## When to use

- Only signaling that something new arrived.
- The count is large or need not be exact.
- A signal on a small icon or tab.

## When not to use

- The number changes what people do (use a badge).
- You announce a new menu item (use a feature dot).
- Something needs handling now (use an alert banner).

## Accessibility

- The dot is decorative, so it's aria-hidden, and the news goes in the button name ("Notifications, new").
- Once opened, the dot and the name go back together.
- A white border keeps it distinct where it overlaps the icon.

## Alternatives

- [Badge](badge.md) — Showing a count.
- [Unread Indicator](unread-indicator.md) — Marking new items in a list one by one.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/notification-dot)
