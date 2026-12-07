# Typewriter · 타이핑 효과

- Slug: `typewriter` · Kind: component · Category: `text-motion` (Text motion)
- Summary: A sentence typed out one letter at a time.
- Summary (ko): 한 글자씩 써지는 문장

A typewriter effect writes a sentence one letter at a time with a blinking cursor at the end. It suggests someone speaking right now, as in a chat assistant's greeting.

## When to use

- The first sentence of an assistant or chatbot.
- A short one-sentence introduction.
- It can be replayed once more.

## When not to use

- Long paragraphs or several sentences (people wait to read).
- Text that must be read right away, such as buttons or notices.
- Endless loops of deleting and rewriting.

## Accessibility

- Screen readers get the whole sentence from the start via sr-only text.
- The typed letters and the cursor are aria-hidden.
- With reduced motion, the whole sentence shows at once and the cursor doesn't blink.
- At 70ms per character, a short sentence finishes in about a second.

## Alternatives

- [Staggered Text Reveal](staggered-text-reveal.md) — Showing several lines in turn.
- [Rotating Words](rotating-words.md) — Changing just one word at a time.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/typewriter)
