# Alert Banner / Push Notification

[Alert Banner](../patterns/alert-banner.md) vs [Push Notification](../patterns/push-notification.md) · Notifications and overlays

- Decide: Must it reach users when the app is not open? — If in the app is enough → Alert Banner; If so → Push Notification
- Question (ko): 화면 안에서 알릴까, 앱 밖에서도 알릴까?

Informing people while they use the site or app versus reaching them through the system notification area.

- Try: Compare a notice shown on the screen with one sent to the phone's notification area.

## Shared

- Tells the user something new.
- Pressing it can open the related screen.
- Holds a short title and a line or two.

## Differences

| Label | Alert Banner | Push Notification |
| --- | --- | --- |
| Shows in | The app or site itself | The phone's notification area |
| App not open | Not seen | Still received |
| Permission | Not needed | The user must allow it |
| Example | Maintenance notice | Your order has shipped |
