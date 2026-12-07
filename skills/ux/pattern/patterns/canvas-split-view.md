# Canvas Split View · 캔버스 분할 뷰

- Slug: `canvas-split-view` · Kind: component · Category: `ai` (AI screens)
- Summary: Editing an AI-generated document side by side with the chat.
- Summary (ko): AI 대화와 생성된 문서·코드를 나란히 두고 함께 편집하는 분할 화면

Canvas split view pairs the conversation on one side with an editable document or code canvas on the other, letting users request revisions and edit directly without losing chat context.

## When to use

- Users iterate on a document, code snippet, or email alongside an AI conversation.
- People need to edit parts of the AI output directly while continuing the thread.
- Long generated outputs would otherwise flood the chat stream and push conversation history out of view.

## When not to use

- Short one- or two-line Q&A exchanges.
- Narrow mobile viewports where side-by-side columns are cramped (use a tab switch or sheet instead).
- Read-only summaries that need no direct editing.

## Accessibility

- Separate the chat pane and the canvas pane into distinct labeled landmarks.
- Give the editable canvas control an accessible name tied to the document title.
- Stack the panes vertically or provide a clean toggle on narrow screens so nothing overlaps.

## Alternatives

- [Split View](split-view.md) — A general list-and-detail split layout outside an AI workspace.
- [Chat Interface](chat-interface.md) — A single conversational thread is enough.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/canvas-split-view)
