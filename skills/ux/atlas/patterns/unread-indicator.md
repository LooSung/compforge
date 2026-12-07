# Unread Indicator · 안 읽음 표시

- Slug: `unread-indicator` · Kind: component · Category: `indicator` (Indicators)
- Summary: Marking items that just arrived.
- Summary (ko): 새로 온 항목 표시

An unread indicator puts a blue dot before items in a list that haven't been opened and sets their titles in bold. Opening an item removes both.

## When to use

- Lists where read status matters, such as email, messages, or notifications.
- People need to scan new items quickly.
- Items are marked read automatically.

## When not to use

- Only a count is needed (use a badge).
- A newly added menu item (use a feature dot).
- Lists where read status means nothing.

## Accessibility

- The dot is decorative, and visually hidden "unread" text is read with the title.
- Unread is shown two ways, with bold text and a dot, not color alone.
- The whole row is a button that opens the item and marks it read.
- Name the list so the number of items is read along with it.

## Alternatives

- [Badge](badge.md) — Showing a count.
- [Notification Center](notification-center.md) — Viewing notifications together.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/unread-indicator)
