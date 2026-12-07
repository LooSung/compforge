# Push Notification · 푸시 알림

- Slug: `push-notification` · Kind: component · Category: `feedback` (Notifications and feedback)
- Summary: A system notification that reaches people outside the app.
- Summary (ko): 앱 밖에서도 소식을 전하는 시스템 알림
- Compare: [Alert Banner / Push Notification](../comparisons/alert-banner-push-notification.md)

Push notifications use the browser or operating system to deliver news when people aren't looking at the app. Show what they will receive first, and ask for permission only when they want it.

## When to use

- News people should know even outside the app, such as a shipment leaving or a booking time.
- People chose the topics they want to receive.
- Timing matters and email would be too late.

## When not to use

- You'd ask for permission as soon as the page opens (most people refuse, and you can't ask again).
- The news isn't wanted, such as ads or nudges to come back.
- It's feedback while people are looking at the app (use a toast or notification center).

## Accessibility

- Request permission only when people press a button that explains what they'll receive.
- If permission is denied or the browser doesn't support it, a role="status" message gives the reason and the fix.
- The on-screen preview is a decorative imitation of a real notification, so it's aria-hidden.
- System notifications follow the operating system's accessibility settings (voice, vibration, do not disturb).

## Alternatives

- [Notification Center](notification-center.md) — Keeping news inside the app to show on the next visit.
- [Toast](toast.md) — Telling people who are looking at the screen right now.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/push-notification)
