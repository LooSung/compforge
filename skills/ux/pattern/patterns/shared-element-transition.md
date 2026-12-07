# Shared Element Transition · 공유 요소 전환

- Slug: `shared-element-transition` · Kind: component · Category: `motion` (Transitions and motion)
- Summary: A thumbnail that grows into the detail screen.
- Summary (ko): 썸네일이 상세 화면으로 커지기

A shared element transition grows a photo from a list into the large photo on the detail screen. The View Transitions API links elements with the same name on both screens; browsers without it simply switch screens.

## When to use

- The same object appears in both the list and the details, such as photos or product cards.
- You visually connect which item was opened.
- Going back shows the original position again.

## When not to use

- The two screens don't share an object (use a page transition).
- Several elements with the same name would exist on one screen.
- Work screens with frequent transitions.

## Accessibility

- When the details open, focus goes to the close button; when they close, it returns to the photo that was pressed.
- Without the API, or with reduced motion, the screen just switches without a transition.
- Each photo comes with a name and a text description.
- Give view-transition-name to only one element at a time.

## Alternatives

- [Zoom Transition](zoom-transition.md) — The whole screen grows out of an icon.
- [Lightbox](lightbox.md) — Viewing a photo large.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/shared-element-transition)
