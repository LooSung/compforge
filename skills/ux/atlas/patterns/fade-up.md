# Fade Up · 페이드 업

- Slug: `fade-up` · Kind: component · Category: `text-motion` (Text motion)
- Summary: Text that rises as it comes into focus.
- Summary (ko): 글자가 위로 움직이며 선명해짐

Fade up is the safest entrance: text rises about 10px from below as it goes from transparent to solid. Showing the heading, body, and button slightly later each guides the reading order.

## When to use

- Short groups of text, such as new feature introductions or empty state notices.
- Key phrases when a screen first opens.
- As the default when other effects look excessive.

## When not to use

- Text people are already reading changes (change it in place).
- Large movements that rise a long way.
- Applying it to every element across the board.

## Accessibility

- Text is in the document from the start, so screen readers don't wait.
- With reduced motion, only opacity changes, without movement.
- The distance is set with a CSS variable, 12px by default.
- Each element starts 120ms after the last, keeping it short.

## Alternatives

- [Blur In](blur-in.md) — Giving a feeling of coming into focus.
- [Scroll Reveal](scroll-reveal.md) — Appearing as people scroll.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/fade-up)
