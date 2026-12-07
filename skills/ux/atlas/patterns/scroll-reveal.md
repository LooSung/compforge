# Scroll Reveal · 스크롤 등장

- Slug: `scroll-reveal` · Kind: component · Category: `motion` (Transitions and motion)
- Summary: Appearing as it scrolls into view.
- Summary (ko): 스크롤해 보일 때 나타나기

Scroll reveal makes content rise slightly or grow into place the moment it enters the screen. IntersectionObserver plays it once on first view, and content is shown from the start where observing isn't supported.

## When to use

- Long pages people skim downward, such as introductions or product lists.
- You lightly signal that the section changed.
- Effects that play once and are done.

## When not to use

- App screens used often (people wait every time).
- Content that must be read right away, such as search results.
- Large effects that keep changing with the scroll position.

## Accessibility

- Without the observer, content shows from the start so nothing stays hidden.
- Once shown, it doesn't hide again.
- With reduced motion, only opacity changes, without movement or zooming.
- The scroll area has a tabIndex and a name, so it can be scrolled with the keyboard.

## Alternatives

- [Stagger](stagger.md) — Showing several items in turn at once.
- [Parallax](parallax.md) — Adding depth with scrolling.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/scroll-reveal)
