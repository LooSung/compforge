# Ease In / Ease Out · 이즈 인·아웃

- Slug: `ease-in-out` · Kind: component · Category: `motion` (Transitions and motion)
- Summary: Easing that shapes the speed at the start and end.
- Summary (ko): 시작과 끝의 속도를 조절하는 이징

Easing curves keep the same distance and time but move slowly at the start, at the end, or at both. Entering elements look natural with ease-out, leaving ones with ease-in, and ones moving between places with ease-in-out.

## When to use

- Elements appearing on screen (ease-out).
- Elements leaving the screen (ease-in).
- Elements moving from one point to another (ease-in-out).

## When not to use

- A constant speed carries meaning, as with progress or spinning loaders (linear).
- Very short changes of 100ms or less (the difference is hard to feel).
- Each screen would pick its own curve (unify them with tokens).

## Accessibility

- The dot is decorative, and the curve's name and values are shown in text.
- With reduced motion, playing moves straight to the end position.
- It moves only with the play button and never repeats on its own.

## Alternatives

- [Spring](spring.md) — Movement that overshoots the target and comes back.
- [Bounce](bounce.md) — Movement that hits the ground and bounces.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/ease-in-out)
