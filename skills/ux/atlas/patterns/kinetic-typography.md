# Kinetic Typography · 키네틱

- Slug: `kinetic-typography` · Kind: concept · Category: `typography-style` (Type styles)
- Summary: Stressing a sentence's meaning or rhythm with motion and speed.
- Summary (ko): 움직임과 속도로 문장의 의미나 리듬 강조

Kinetic typography makes letters pop up in turn or move to stress a sentence's rhythm and meaning. Motion stops with reduced motion, and screen readers get the whole phrase at once.

## When to use

- Short staging in videos, ads, or a first screen.
- Phrases where rhythm matters.
- Drawing attention once.

## When not to use

- It keeps repeating and disrupts other content.
- Long sentences.
- There's no way to stop it.

## Accessibility

- Motion plays only under motion-safe, so it stops with reduced motion.
- Even when letters are split one by one, screen readers get the whole phrase through aria-label.
- Use continuously repeating motion only for short staging.
- A toggle to compare with plain text shows the difference the effect makes.

## Alternatives

- [Rotating Words](rotating-words.md) — Swapping one word at a time.
- [Staggered Text Reveal](staggered-text-reveal.md) — Appearing only once.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/kinetic-typography)
