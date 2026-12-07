# Chevron › · 쉐브론

- Slug: `chevron` · Kind: concept · Category: `icon-names` (Icon names)
- Summary: An angle bracket for next or expand.
- Summary (ko): 꺾쇠, 다음·펼침

The chevron is a V turned on its side, named after the rank insignia on military uniforms. Pointing right means going into the next screen, left means going back, and down means expanding.

## When to use

- Rows that lead into a sub-screen when pressed, as in settings lists.
- Back buttons.
- The expand indicator of an accordion.

## When not to use

- Dropdown indicators (a caret is more common).
- External links (use an outward arrow icon).
- Purely decorative use without direction.

## Accessibility

- The chevron is decorative, so it's aria-hidden, and the whole row is the button.
- Back buttons name the screen they return to in text.
- When the screen changes, move focus to the new screen's first button.
- When rotating the icon shows expansion, use aria-expanded too.

## Alternatives

- [Caret ▾](caret.md) — Marking a dropdown with a small triangle.
- [Back Navigation](back-navigation.md) — The full pattern for going back.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/chevron)
