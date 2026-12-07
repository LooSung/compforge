# Fade · 페이드

- Slug: `fade` · Kind: component · Category: `motion` (Transitions and motion)
- Summary: Appearing and disappearing with opacity.
- Summary (ko): 투명도로 나타나고 사라지기

A fade is the calmest transition: only opacity changes as an element appears or disappears. Appearing uses CSS @starting-style, and the element is removed only after the exit transition ends.

## When to use

- Short notices such as Saved.
- The position stays and only the content changes.
- In place of other movement under reduced motion.

## When not to use

- Showing where something came from matters (use a slide).
- A long fade would delay the content.
- Fades that repeat like blinking.

## Accessibility

- The notice sits in a role=status region, so screen readers hear it too.
- While disappearing, it's marked aria-hidden.
- With reduced motion, it's added and removed without a transition.
- Notices that disappear on their own stay for at least 2 seconds.

## Alternatives

- [Slide](slide.md) — The direction of appearance carries meaning.
- [Toast](toast.md) — The full pattern for result notices.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/fade)
