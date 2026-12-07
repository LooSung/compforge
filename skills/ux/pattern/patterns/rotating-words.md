# Rotating Words · 단어 바꾸기

- Slug: `rotating-words` · Kind: component · Category: `text-motion` (Text motion)
- Summary: Words taking turns in one spot.
- Summary (ko): 한 자리의 단어가 차례로 바뀌기

Rotating words lift the last word of a sentence out at a fixed interval and bring the next one up. One sentence shows several uses, and a pause button stops it at any time.

## When to use

- One sentence fits several uses, such as design, documents, and presentations.
- Large headings on an introduction page.
- The words are of similar length.

## When not to use

- Information people must read in the changing word.
- Text inside buttons or links.
- It moves for more than 5 seconds with no way to stop it.

## Accessibility

- Screen readers hear all the words at once and aren't told about each change.
- A pause button stops the motion (WCAG 2.2.2).
- With reduced motion, it stays on the first word and the button is hidden.
- The pause button announces its state with aria-pressed.

## Alternatives

- [Typewriter](typewriter.md) — Typing out one sentence once.
- [Marquee](marquee.md) — Streaming several items continuously.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/rotating-words)
