# Message Reply · 메시지 답장

- Slug: `message-reply` · Kind: component · Category: `messaging` (Messaging)
- Summary: Quote a message in your reply, and jump back to it from the quote.
- Summary (ko): 특정 메시지를 인용해 답하고 인용을 눌러 원래 메시지로 이동

Pick a message in a chat and answer it with a quote. A strip above the field shows what you are replying to, and the quote in the sent bubble jumps back to the original message.

## When to use

- The chat moves fast and it is unclear which message an answer is for.
- Answering only one of several questions in a group chat.
- Bringing back an older message to continue from it.

## When not to use

- One-to-one chats where answers only follow the message just before (the quote is clutter).
- Discussions where replies nest deeply (use a comment thread).
- Quoting a long post whole (show only a line or two).

## Accessibility

- The reply button reads whose message it is, such as "Reply to Kim Haneul's message".
- Choosing reply moves focus to the field, with a cancel reply button beside it.
- Make the quote a button that moves to the original message, and highlight it briefly.

## Alternatives

- [Comment Thread](comment-thread.md) — Replies run several levels deep.
- [Mention](mention.md) — Calling on a specific person to answer.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/message-reply)
