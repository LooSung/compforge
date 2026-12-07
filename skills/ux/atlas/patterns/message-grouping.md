# Message Grouping · 말풍선 묶음

- Slug: `message-grouping` · Kind: component · Category: `messaging` (Messaging)
- Summary: Group one person's bubbles sent in the same minute, split by day.
- Summary (ko): 같은 사람이 같은 분에 보낸 말풍선을 묶고 날짜로 나눔

Messages one person sends in the same minute become one group, with the name shown once above it and the time once beside the last bubble. A divider marks each new day.

## When to use

- Chats where one person sends several short messages in a row.
- Conversations that run over several days, where it matters when something was said.
- Repeated names and times make the conversation look long.

## When not to use

- Records where every message's author and time matter (support transcripts, audit logs).
- Posts that each take their own replies and reactions, like comments (use a comment thread).
- Simple lists of one-off notifications.

## Accessibility

- Make the conversation role="log" so new messages are read in order.
- The name and time show once on screen but stay on every bubble as hidden text.
- Group each day in a region named by its date so people can skip day by day.

## Alternatives

- [Comment Thread](comment-thread.md) — Each post takes its own replies.
- [Activity Feed](activity-feed.md) — Showing many people's activity in time order.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/message-grouping)
