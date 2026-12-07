# Hover Card · 호버 카드

- Slug: `hover-card` · Kind: component · Category: `overlay` (Overlays)
- Summary: A preview card that appears when hovering a link.
- Summary (ko): 링크에 올리면 뜨는 미리보기 카드

A hover card shows a summary of a person or link when the pointer rests on it for a moment, so people can see who or what it is without leaving the page.

## When to use

- You show a short profile for a name, such as a mention in a comment.
- Previewing a link before opening it would help.
- The information is nice to know but not necessary.

## When not to use

- The card needs controls such as buttons or inputs (use a popover).
- Touch is the main way people use it (there's no hover).
- The information is essential to the task.

## Accessibility

- It also opens right away on keyboard focus, and Esc closes it.
- An opening delay (0.5 seconds) keeps the card from flashing when the pointer only passes over the link, and a closing delay lets the pointer move onto the card.
- The card only repeats what the link points to, so it's aria-hidden and contains nothing focusable.
- The link itself leads to the full information, so people who never see the card can still reach it.

## Alternatives

- [Tooltip](tooltip.md) — A one-line explanation.
- [Popover](popover.md) — Opened by a click and used from inside.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/hover-card)
