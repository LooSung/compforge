# Thinking Indicator · 생각 중 표시

- Slug: `thinking-indicator` · Kind: component · Category: `ai` (AI screens)
- Summary: Showing that an answer is being prepared.
- Summary (ko): 답을 만드는 중 표시

A thinking indicator moves three dots up and down where the reply bubble will be, saying the assistant is thinking. After three seconds, it also shows the elapsed time so it doesn't look stuck.

## When to use

- There's a wait before the first character appears.
- You want to reserve the bubble's place in advance.
- Steps that take time, such as running tools.

## When not to use

- Answers that come out at once.
- Work with several steps (use agent steps).
- Work whose progress is known (use a progress bar).

## Accessibility

- Announce the thinking message with role=status.
- The dots are decorative, so they're aria-hidden and stop with reduced motion.
- If it takes long, the elapsed time is added in words.
- The ask button is disabled while waiting.

## Alternatives

- [Streaming Text](streaming-text.md) — After the answer starts arriving.
- [Agent Steps](agent-steps.md) — Telling what's being done step by step.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/thinking-indicator)
