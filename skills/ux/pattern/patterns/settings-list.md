# Settings List · 설정 목록

- Slug: `settings-list` · Kind: component · Category: `settings` (Settings and permissions)
- Summary: Settings that combine instant switches and rows that lead to another screen.
- Summary (ko): 바로 바뀌는 스위치와 다음 화면으로 가는 줄을 묶은 설정

A settings list groups settings by topic, such as notifications, display, and account. Switches apply the moment they're pressed, rows with values show the current value and lead to a chooser, and risky rows such as delete account sit at the bottom in a different color.

## When to use

- Settings span several topics.
- On/off settings mix with settings you choose from.
- The settings tab of a mobile app.

## When not to use

- Long forms that apply only after pressing save.
- There are only two or three items.
- You'd bury frequently changed settings deep.

## Accessibility

- Switches are checkboxes with role="switch", so their on state is read.
- Rows with values are buttons whose names include the current value.
- Each topic is grouped under a heading, so people can move by heading.

## Alternatives

- [Switch](switch.md) — A single on/off row.
- [List](list.md) — Ordinary lists that aren't settings.
- [Notification Settings](notification-settings.md) — Choosing notifications in detail by channel.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/settings-list)
