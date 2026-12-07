# Parallax · 패럴랙스

- Slug: `parallax` · Kind: component · Category: `motion` (Transitions and motion)
- Summary: A background that moves at a different speed.
- Summary (ko): 배경이 다른 속도로 움직이기

Parallax moves the picture behind more slowly than the text in front while scrolling, adding depth. Writing the scroll position straight into the style, instead of re-rendering state, keeps it smooth; with reduced motion, everything scrolls together.

## When to use

- The top of an introduction page where mood matters, such as travel or campaigns.
- Short text sits over a large picture.
- In only one or two places on a page.

## When not to use

- Screens centered on reading or tasks.
- Several layers move far in different directions (it causes motion sickness).
- Services used on many low-end devices.

## Accessibility

- The background is decorative, so it's aria-hidden.
- With reduced motion, the background scrolls along at the same speed (WCAG 2.3.3).
- The scroll area has a tabIndex and a name, so it can be scrolled with the keyboard.
- Text sits in a white area that doesn't overlap the background, so contrast holds.

## Alternatives

- [Scroll Reveal](scroll-reveal.md) — Moving content only once as it appears.
- [Hero Section](hero-section.md) — Emphasizing the first screen without motion.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/parallax)
