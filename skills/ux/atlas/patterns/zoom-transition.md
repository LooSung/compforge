# Zoom Transition · 줌 전환

- Slug: `zoom-transition` · Kind: component · Category: `motion` (Transitions and motion)
- Summary: A screen growing out of its icon.
- Summary (ko): 아이콘에서 화면이 커져 나오기

A zoom transition grows a screen out of the app icon that was pressed and shrinks it back into the icon on close. Setting transform-origin to the pressed position shows where the screen came from.

## When to use

- A full screen opens from an icon or card.
- You show it returning to its original place after closing.
- The same kind of screen opens from several entry points.

## When not to use

- The opened screen has no relation to the pressed element.
- Wide desktop screens where a big zoom can cause motion sickness.
- The pressed element itself should grow (use a shared element transition).

## Accessibility

- On open, focus goes to the Home button; on close, it returns to the icon that was pressed.
- While open, the icons behind are inert, so Tab doesn't enter them.
- With reduced motion, it opens and closes without zooming.
- The opened screen gets a name with aria-label.

## Alternatives

- [Shared Element Transition](shared-element-transition.md) — The same object is on both screens.
- [Page Transition](page-transition.md) — Going deeper from a list into details.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/zoom-transition)
