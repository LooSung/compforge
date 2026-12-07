# Offline State · 오프라인

- Slug: `offline-state` · Kind: component · Category: `empty-error` (Empty states and errors)
- Summary: What to show when the connection drops.
- Summary (ko): 연결이 끊겼을 때의 안내

An offline state explains what's wrong when the network connection drops and says the content will reload on its own once connected. A button lets people retry themselves.

## When to use

- Content that needs the network, such as live lists or feeds.
- Mobile settings where connections drop often, such as subways or elevators.
- Some saved content stays viewable, and you say so.

## When not to use

- Server errors (the connection is fine, so use an error state).
- Brief drops that reconnect at once (retry quietly).
- It would clear a form in progress (keep the input and report it in a banner above).

## Accessibility

- Announce the lost connection with role="status" without moving focus.
- Subscribe to the online and offline events with useSyncExternalStore so content returns as soon as the connection does.
- The icon is decorative, so it's aria-hidden, and the message describes the situation.
- The result of retrying ("Still not connected") is stated in words too.

## Alternatives

- [Error State](error-state.md) — The server or the request itself failed.
- [Alert Banner](alert-banner.md) — Reporting only the connection while leaving the screen as is.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/offline-state)
