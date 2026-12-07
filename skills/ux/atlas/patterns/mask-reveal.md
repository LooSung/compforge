# Mask Reveal · 마스크 리빌

- Slug: `mask-reveal` · Kind: component · Category: `text-motion` (Text motion)
- Summary: Text rising out from behind a mask.
- Summary (ko): 가림 아래에서 글자가 올라옴

A mask reveal hides each line below an invisible edge and slides it up into view. Each line starts one line-height down inside an overflow-hidden box.

## When to use

- Weighty large headings, such as a campaign or collection launch.
- Two or three short lines on a dark background.
- Lines with an order, such as release dates.

## When not to use

- Small text (the motion is hard to see).
- Long sentences whose line breaks differ by screen.
- Reading-focused body text.

## Accessibility

- Screen readers get every line at once via sr-only text.
- The moving lines are aria-hidden.
- With reduced motion, they show at once.
- Padding below each line box keeps descenders and final consonants from being cut off.

## Alternatives

- [Staggered Text Reveal](staggered-text-reveal.md) — Appearing through opacity without a mask.
- [Blur In](blur-in.md) — Blurry text coming into focus.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/mask-reveal)
