# Streaming Text · 스트리밍 응답

- Slug: `streaming-text` · Kind: component · Category: `ai` (AI screens)
- Summary: An answer that arrives as if being written.
- Summary (ko): 답이 써지듯 들어오기

Streaming text shows an answer a few characters at a time as it's generated, with a cursor at the end. While writing, it stays aria-busy so screen readers don't read every fragment, and stopping keeps what was written so far.

## When to use

- AI answers that take a few seconds to complete.
- You want to show the first characters fast to shorten the wait.
- It must be possible to stop midway.

## When not to use

- Short answers that come out at once.
- Formats best viewed when complete, such as tables or code.
- Deliberately slow staging.

## Accessibility

- Keep aria-busy on while writing so the finished answer is read at once.
- The cursor is decorative, so it's aria-hidden, and it doesn't blink with reduced motion.
- The stop button sits in the same spot as the send button.
- Use white-space: pre-wrap to keep line breaks.

## Alternatives

- [Typewriter](typewriter.md) — Typing out a fixed sentence for effect.
- [Thinking Indicator](thinking-indicator.md) — The wait before the first character.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/streaming-text)
