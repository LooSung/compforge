# Double Tap · 두 번 눌러 좋아요

- Slug: `double-tap` · Kind: component · Category: `gesture` (Gestures)
- Summary: Double-tapping a photo to like it.
- Summary (ko): 사진을 두 번 눌러 좋아요

A double tap on a photo likes it, with a heart that grows briefly and fades. A double tap only likes and never unlikes; the like button beside it turns the like on and off.

## When to use

- People react quickly in a photo-focused feed.
- A button doing the same is visible on screen.
- A light reaction where an accidental tap does no harm.

## When not to use

- Screens where a double tap zooms (the gestures overlap).
- Actions with big consequences, such as buying or deleting.
- There's only the gesture and no button.

## Accessibility

- The like button announces its state with aria-pressed and can be toggled with the keyboard.
- The heart effect is decorative, so it's aria-hidden.
- touch-manipulation prevents the browser's double-tap zoom and removes the delay.
- The growing heart turns off with reduced motion.

## Alternatives

- [Like Button](like-button.md) — Reacting with a visible button.
- [Emoji Reaction](emoji-reaction.md) — Choosing among several feelings.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/double-tap)
