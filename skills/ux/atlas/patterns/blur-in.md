# Blur In · 블러 인

- Slug: `blur-in` · Kind: component · Category: `text-motion` (Text motion)
- Summary: Blurry text coming into focus.
- Summary (ko): 흐린 글자가 선명해짐

Blur in brings faint, blurry text into focus. It gives a short sentence a calm, refined feel; the blur filter is expensive, so use it on a single heading line.

## When to use

- Short texts where mood matters, such as a quote of the day.
- Large headings over photos.
- Once, when a screen first opens.

## When not to use

- Large areas or long body text (it's costly).
- Services used on many low-end devices.
- Notices that must be read quickly.

## Accessibility

- Text is in the document from the start, so screen readers don't wait.
- With reduced motion, it shows at once without blur.
- The blur finishes within 700ms, so it doesn't hold up reading for long.
- Text contrast against the background is at least 4.5:1 in the final state.

## Alternatives

- [Fade Up](fade-up.md) — Appearing more lightly.
- [Mask Reveal](mask-reveal.md) — Lines rising from behind a mask.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/blur-in)
