# Staggered Text Reveal · 글자·줄 순차 등장

- Slug: `staggered-text-reveal` · Kind: component · Category: `text-motion` (Text motion)
- Summary: Lines or words appearing at intervals.
- Summary (ko): 줄이나 단어가 간격을 두고 나타나기

A staggered text reveal brings the lines or words of a heading up from below at short intervals. Appearing in reading order brings out the rhythm of the sentence.

## When to use

- Large headings of two or three lines.
- The first screen of an introduction page.
- Copy where the rhythm of the sentence matters.

## When not to use

- Long paragraphs (the last word appears too late).
- Headings on screens people see often.
- Korean split letter by letter (final consonants and shapes look awkward).

## Accessibility

- Screen readers get the whole sentence at once via sr-only text.
- The split lines and words are aria-hidden so they aren't read in pieces.
- With reduced motion, everything shows at once.
- The unit choice is a set of radio buttons, changeable with the keyboard.

## Alternatives

- [Mask Reveal](mask-reveal.md) — Lines rising from behind a mask.
- [Stagger](stagger.md) — Showing cards or list items in turn.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/staggered-text-reveal)
