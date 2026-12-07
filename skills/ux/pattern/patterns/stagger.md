# Stagger · 순차 등장

- Slug: `stagger` · Kind: component · Category: `motion` (Transitions and motion)
- Summary: Showing several elements one after another at short intervals.
- Summary (ko): 여러 요소를 짧은 간격으로 차례로 보여 주기

Stagger brings list items up one after another from the top instead of all at once. Keep the gap to tens of milliseconds per item and finish the whole sequence within 400ms.

## When to use

- The first display of a newly loaded list or search results.
- Showing a few cards at once.
- Lightly guiding the reading order.

## When not to use

- There are so many items that the last ones appear late.
- Every time the same list re-renders (only the first time).
- Long gaps that deliberately delay content.

## Accessibility

- Every item is in the document from the start, so screen readers don't wait.
- With reduced motion, everything appears at once.
- The interval choice is a set of radio buttons, changeable with the keyboard.
- The list gets a name with aria-label.

## Alternatives

- [Scroll Reveal](scroll-reveal.md) — Appearing as people scroll.
- [Skeleton](skeleton.md) — Showing placeholders while loading.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/stagger)
