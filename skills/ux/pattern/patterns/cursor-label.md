# Cursor Label · 커서 라벨

- Slug: `cursor-label` · Kind: component · Category: `cursor` (Cursor effects)
- Summary: A word beside the pointer saying what a press does.
- Summary (ko): 포인터 옆에 누르면 할 일을 표시

A cursor label puts a short word such as Play beside the pointer to say what a press will do. Photos and videos need no button drawn on top.

## When to use

- When a whole picture is the button, such as a video or work.
- When the picture alone does not tell what a press does.
- When one or two words are enough.

## When not to use

- Long explanations (use a tooltip or text).
- Touch-only screens.
- When the label would hide important content.

## Accessibility

- The label is aria-hidden; the button name says the same.
- The real pointer stays visible.
- Keyboard focus is shown with a ring.

## Alternatives

- [Tooltip](tooltip.md) — A hint fixed beside a control.
- [Hover Reveal](hover-reveal.md) — Showing a photo instead of a word.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/cursor-label)
