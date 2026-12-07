# Unread Count · 안 읽은 사람 수

- Slug: `unread-count` · Kind: component · Category: `messaging` (Messaging)
- Summary: How many people in a group chat have not read your message yet.
- Summary (ko): 단체 대화에서 내 메시지를 아직 안 읽은 사람 수

A small number beside a message in a group chat showing how many people have not read it yet. It goes down as people come in and read, and disappears once everyone has.

## When to use

- Showing how many people in a group chat have not read your message yet.
- When it matters that everyone has read something, such as an announcement.
- Showing read status small on one line without breaking the flow of the chat.

## When not to use

- Services where showing reads puts pressure on people (let them turn it off).
- Large rooms with hundreds of people (the number loses meaning).
- When who read it matters by name (show a separate list of readers).

## Accessibility

- Add hidden text such as "2 unread" so the bare number is not read alone.
- Do not announce each change; let it be read along with the message.
- Do not rely on colour; the number carries the meaning itself.

## Alternatives

- [Badge](badge.md) — Showing unread message counts in the chat list.
- [Typing Indicator](typing-indicator.md) — Saying the other person is writing a reply right now.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/unread-count)
