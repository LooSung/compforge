# Animated Highlight · 강조 애니메이션

- Slug: `animated-highlight` · Kind: component · Category: `text-motion` (Text motion)
- Summary: A highlighter stroke across the key phrase.
- Summary (ko): 핵심 구절에 형광펜이 칠해짐

An animated highlight paints a highlighter behind the key phrase of a sentence from left to right. It paints once on first view, and because it's a real mark element, the emphasis stays even without motion.

## When to use

- The single most important condition in pricing or benefit details.
- A phrase that must be remembered within a long sentence.
- A section seen for the first time after scrolling down.

## When not to use

- Several places in one paragraph (the emphasis fades).
- Colors that could look like links.
- Emphasizing only favorable terms while hiding unfavorable ones.

## Accessibility

- It's a mark element, so the emphasis carries meaning too.
- Without the observer, or with reduced motion, it appears already painted.
- The text color stays the same and only the background is painted, so contrast holds.
- Once painted, it isn't erased again.

## Alternatives

- [Fade Up](fade-up.md) — Calmly showing the whole sentence.
- [Badge](badge.md) — Emphasizing with a short tag.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/animated-highlight)
