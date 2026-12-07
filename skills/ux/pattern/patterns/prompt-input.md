# Prompt Input · 프롬프트 입력

- Slug: `prompt-input` · Kind: component · Category: `ai` (AI screens)
- Summary: An input with attachments and send or stop.
- Summary (ko): 첨부와 전송·중지가 있는 입력창

A prompt input is where people write a question, growing up to a few lines as the text gets longer. Enter sends and Shift+Enter adds a line, and while an answer is being generated, the send button turns into a stop button in the same spot.

## When to use

- The bottom of a chat-style AI screen.
- Files can be sent along.
- Answer generation must be stoppable midway.

## When not to use

- One-line search queries (use a search field).
- Writing long text (use a multi-line input or an editor).
- You'd put send and stop in different places.

## Accessibility

- The input gets a name from a hidden label.
- Each icon button has a name, such as Send or Stop.
- Enter during Korean input composition doesn't send.
- The send button is disabled while the input is empty.

## Alternatives

- [Search Field](search-field.md) — Taking a one-line query.
- [Textarea](textarea.md) — Writing long text.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/prompt-input)
