# Chat Interface · 채팅 화면

- Slug: `chat-interface` · Kind: component · Category: `ai` (AI screens)
- Summary: A conversation in speech bubbles.
- Summary (ko): 주고받는 말풍선 대화

A chat interface stacks your messages in bubbles on the right and replies on the left. It follows new messages only when people are at the bottom; if they scrolled up to read, it holds its place and shows a new messages button.

## When to use

- Screens where questions and answers continue, such as AI assistants or support.
- People reread earlier messages and ask follow-ups.
- Answers are mostly short paragraphs.

## When not to use

- Searches asked once and done (use a search results screen).
- Producing long documents (use an editor screen).
- Replacing every feature of a messenger used by many people at once.

## Accessibility

- The conversation list announces new messages with role=log and aria-live.
- Each bubble has screen reader text saying who spoke, you or the assistant.
- Scrolling isn't hijacked while people read further up.
- The conversation area has a tabIndex so it scrolls with the keyboard.

## Alternatives

- [Prompt Input](prompt-input.md) — The input below the conversation.
- [Comment Thread](comment-thread.md) — Asynchronous conversations with replies.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/chat-interface)
