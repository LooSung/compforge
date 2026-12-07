# Blend Mode Cursor · 블렌드 커서

- Slug: `blend-cursor` · Kind: component · Category: `cursor` (Cursor effects)
- Summary: A circle that follows the pointer and inverts colours.
- Summary (ko): 포인터를 따라다니며 색을 뒤집는 원

A blend mode cursor is a circle that follows the pointer and inverts what is under it. It uses mix-blend-mode: difference, so black letters turn white and a white background turns black.

## When to use

- Black-and-white screens built on large type.
- Introductions with a strong character, such as exhibitions or fashion.
- First screens with little text.

## When not to use

- Screens for long reading.
- Grey backgrounds (inverting changes little).
- When people must hit small buttons.

## Accessibility

- The real pointer stays visible.
- The circle is aria-hidden and never takes clicks.
- It does not appear on touch screens.

## Alternatives

- [Spotlight](spotlight.md) — Lighting up instead of inverting.
- [Cursor Label](cursor-label.md) — Saying what a press will do.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/blend-cursor)
