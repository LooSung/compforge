# Text Scramble · 글자 섞기

- Slug: `text-scramble` · Kind: component · Category: `text-motion` (Text motion)
- Summary: Letters that scramble and then settle.
- Summary (ko): 섞였다가 맞춰지는 글자

Text scramble cycles quickly through symbols and settles into the real letters one by one from the left. It stages the moment something is processed and a result appears, as in connecting or decoding.

## When to use

- The moment a result comes out, such as connected or verified.
- Brands with a technical or security feel.
- A single short heading.

## When not to use

- Long sentences or body text.
- Dragging it out to hide the real processing time.
- Status messages that repeat often.

## Accessibility

- Screen readers get only the real sentence via sr-only text.
- The scrambling symbols are aria-hidden.
- The result message sits in a role=status region, so changes are announced.
- With reduced motion, it shows the result without scrambling.

## Alternatives

- [Typewriter](typewriter.md) — Calmly typing out one letter at a time.
- [Fade](fade.md) — Quietly changing the result.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/text-scramble)
