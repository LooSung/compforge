# Reduced Motion · 동작 줄이기 대응

- Slug: `reduced-motion` · Kind: component · Category: `motion` (Transitions and motion)
- Summary: An alternative for people who reduce motion.
- Summary (ko): 움직임을 줄인 사용자를 위한 대안

For people who turned on reduced motion on their device, the same change is shown with a short fade instead of a large movement. Motion isn't removed but made gentler, and the message stays the same.

## When to use

- There's movement across the screen, zooming, rotation, or parallax.
- Animations play on their own.
- As the default for every motion component.

## When not to use

- Progress indicators where the motion is the information (keep them, perhaps slower).
- Very small changes in color or shadow (already calm enough).
- You'd ignore the setting and offer only a site toggle.

## Accessibility

- Subscribe to the prefers-reduced-motion media query with useSyncExternalStore so a changed setting applies at once.
- With reduced motion, use only a 160ms fade instead of movement or zooming (WCAG 2.3.3).
- Even when the motion changes, the content and order stay the same.
- The preview checkbox only imitates the setting and doesn't change the system setting.

## Alternatives

- [Fade](fade.md) — Appearing and disappearing without movement.
- [Toast](toast.md) — Reporting a result in words.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/reduced-motion)
