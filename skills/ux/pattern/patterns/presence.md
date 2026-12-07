# Presence · 접속 상태

- Slug: `presence` · Kind: component · Category: `indicator` (Indicators)
- Summary: Showing online and away.
- Summary (ko): 온라인, 자리 비움 표시

Presence puts a small dot on the corner of an avatar to show whether the person is online or away. People can change their own status.

## When to use

- Team member lists in messengers or collaboration tools.
- You show whether someone can answer right away.
- People let others know their own status.

## When not to use

- Services where privacy matters (let people choose to share their status).
- The state of services or devices (use a status dot).
- It can't be updated in real time.

## Accessibility

- The status is included in the avatar's name, read as "Kim Haneul, away".
- Away is a half circle and offline an empty circle, so the shape differs, not color alone.
- Lists also show the status in words.
- Your own status changes with a native select.

## Alternatives

- [Status Dot](status-dot.md) — The state of something other than a person.
- [Avatar](avatar.md) — Showing just the person, without status.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/presence)
