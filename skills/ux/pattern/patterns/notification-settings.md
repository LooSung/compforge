# Notification Settings · 알림 설정

- Slug: `notification-settings` · Kind: component · Category: `settings` (Settings and permissions)
- Summary: A table for choosing notifications by topic and channel.
- Summary (ko): 받을 알림을 주제와 채널별로 고르는 표
- Compare: [Follow / Subscribe to Notifications](../comparisons/follow-subscribe-to-notifications.md)

Notification settings put topics such as orders, events, and comments in rows and app push, email, and text in columns, so people pick only the combinations they want. Required notifications are checked and locked with the reason, and quiet hours sit alongside.

## When to use

- There are several notification topics and channels.
- Consent to promotional notifications is collected per channel.
- Some notifications must always be sent.

## When not to use

- There's only one notification (use a switch).
- Only turning everything off at once is needed.
- You'd lock non-essential notifications on.

## Accessibility

- A table and caption read the topic and channel headers for each cell.
- Each checkbox's name combines the topic and channel.
- Required notifications are disabled, with the reason tied through aria-describedby.

## Alternatives

- [Settings List](settings-list.md) — A few switches by topic are enough.
- [Checkbox](checkbox.md) — The basic form of a single checkbox.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/notification-settings)
