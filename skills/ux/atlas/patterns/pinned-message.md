# Pinned Message · 공지 고정

- Slug: `pinned-message` · Kind: component · Category: `messaging` (Messaging)
- Summary: Keep an important message above the chat, and jump to it on tap.
- Summary (ko): 중요한 메시지를 대화 위에 걸어 두고 누르면 원래 위치로 이동

An important message, such as a meeting time, hangs at the top of the chat as a notice. It stays in sight as the chat grows, pressing it moves to the original message, and it can be unpinned when no longer needed.

## When to use

- Messages people need to keep seeing however long the chat runs, such as a meeting time and place.
- Notices that newcomers to a group chat should read first.
- Hanging the answer on top when the same question keeps coming up.

## When not to use

- Notices pile up (keep a separate list of notices).
- News that only needs a brief mention (use a callout or a notification).
- The chat is short enough that scrolling up finds it quickly.

## Accessibility

- The pin button uses aria-pressed to say which message is pinned.
- Make the banner a "Go to pinned message" button and highlight the message briefly.
- Give the unpin button a readable name instead of ✕.

## Alternatives

- [Callout](callout.md) — Pointing something out clearly within a page.
- [Message Reply](message-reply.md) — Bringing back an older message to continue from it.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/pinned-message)
