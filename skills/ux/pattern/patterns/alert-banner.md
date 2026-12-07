# Alert Banner · 배너 알림

- Slug: `alert-banner` · Kind: component · Category: `feedback` (Notifications and feedback)
- Summary: A message at the top of the page that stays until dismissed.
- Summary (ko): 사용자가 닫기 전까지 남아 있는 페이지 상단 안내
- Compare: [Alert Banner / Push Notification](../comparisons/alert-banner-push-notification.md)

An alert banner stays at the top of a page or section until people read it or act on it. Its tone follows the severity: information, success, warning, or error.

## When to use

- You report a state that needs action, such as a failed payment or an account problem.
- You announce something with a deadline, such as a closing date or upcoming maintenance.
- You keep showing a state that affects the whole page.

## When not to use

- You're reporting a light result of something just done.
- You'd stack several marketing messages.
- The error belongs to a specific field.

## Accessibility

- Match the severity: role="alert" for errors, role="status" for the rest.
- Convey severity with an icon and a title, not color alone.
- The close button is icon-only, so give it an aria-label.
- Keep a contrast of at least 4.5:1 between text and background.

## Alternatives

- [Toast](toast.md) — A result that only needs to show briefly.
- [Inline Validation](inline-validation.md) — A field-level error.
- [Modal Dialog](modal-dialog.md) — When an immediate decision is needed.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/alert-banner)
