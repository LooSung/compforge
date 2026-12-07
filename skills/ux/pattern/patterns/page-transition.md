# Page Transition · 페이지 전환

- Slug: `page-transition` · Kind: component · Category: `motion` (Transitions and motion)
- Summary: A transition that shows where the new screen came from.
- Summary (ko): 새 화면이 어디서 왔는지 보여 주는 전환

A page transition slides in from the side when going from a list to its details and moves the opposite way going back, showing which screen comes first. Unrelated screens fade through, and temporary screens rise from the bottom as a modal.

## When to use

- Moving between screens with depth, such as a list and its details.
- Switching tabs or sections (fade through).
- Briefly opening a task screen (modal).

## When not to use

- Small changes within the same screen (move only that element).
- Screens people move between quickly and often (the transition becomes a wait).
- Long transitions over 300ms.

## Accessibility

- When the screen changes, move focus to the new screen so keyboard and screen reader users don't lose their place.
- Going back moves the opposite way, consistently showing which screen comes first.
- With reduced motion, every transition becomes a short fade.
- The content changes immediately even during the transition, so no one waits for the animation.

## Alternatives

- [Shared Element Transition](shared-element-transition.md) — The pressed element continues into the next screen.
- [Zoom Transition](zoom-transition.md) — A screen grows out of an icon or card.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/page-transition)
