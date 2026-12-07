# Notification Center · 알림 센터

- Slug: `notification-center` · Kind: component · Category: `feedback` (Notifications and feedback)
- Summary: A panel that collects past notifications.
- Summary (ko): 쌓인 알림을 모아 보는 패널

A notification center shows the unread count on a bell icon and opens a panel of recent notifications when pressed, so people can catch up on toasts they missed.

## When to use

- News piles up while people are away, such as comments, deliveries, and approval requests.
- People need to see notifications again that a toast showed once.
- You need to tell read from unread.

## When not to use

- The service rarely has notifications (an empty bell is just noise).
- The notification is urgent and needs action now (use a banner or dialog).
- It's the result of something just done (use a toast).

## Accessibility

- Put the unread count in the button name ("Notifications, 3 unread") instead of relying on a red badge.
- Connect the button to the panel with aria-expanded and aria-controls.
- The panel opens as a non-modal dialog that takes focus; when Esc or an outside click closes it, focus returns to the bell.
- Add visually hidden "(unread)" text to unread items so the blue dot's meaning comes across.

## Alternatives

- [Toast](toast.md) — Briefly reporting what just happened.
- [Popover](popover.md) — Showing general information or settings that aren't notifications.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/notification-center)
