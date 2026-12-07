# Figure-Ground · 전경과 배경

- Slug: `figure-ground` · Kind: concept · Category: `ux-laws` (UX laws)
- Summary: People split a view into what's in front and the ground behind it.
- Summary (ko): 사람은 화면을 앞에 놓인 것과 뒤의 바탕으로 나눠 본다

A gestalt principle: people divide what they see into a figure in front and the ground behind it. Dimming the page behind a modal lifts the dialog forward and makes clear where to look.

## Origin

Danish psychologist Edgar Rubin introduced it in 1915 with "Rubin's vase", which reads as either a vase or two faces, and it became a principle of gestalt psychology.

## Example

When the share sheet opens, the screen behind it is dimmed, so the sheet becomes the figure and the page becomes the ground. What to deal with now is obvious without a word.

Source: Apple Support — https://support.apple.com

## When to use

- Making layers that float on top, such as modals, bottom sheets and popovers.
- Putting text over a photo.
- Lifting a selected item away from its surroundings.

## When not to use

- Low contrast between figure and ground buries the text.
- Shadows on every element erase the sense of front and back.

## Accessibility

- When a modal opens, make the background inert and keep focus inside.
- Even with a dimmed background, keep text inside the modal at 4.5:1 contrast or more.

## Alternatives

- [Modal Dialog](modal-dialog.md) — A screen that blocks the page and floats on top.
- [Elevation](elevation.md) — Telling heights apart with shadows.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/figure-ground)
