# Law of Similarity · 유사성의 법칙

- Slug: `law-of-similarity` · Kind: concept · Category: `ux-laws` (UX laws)
- Summary: Elements that look alike are assumed to share the same role or behavior.
- Summary (ko): 모양·색·크기가 비슷한 요소는 서로 같은 기능이나 성격으로 인식된다

Consistent shape, color, and styling unify controls that perform similar roles while visually separating primary actions from secondary ones.

## Origin

A Gestalt principle observing that elements sharing similar color, shape, or size are perceived as belonging to the same functional group even when separated.

## Example

Keeping secondary actions like Copy and Export in the same outline style while giving only Share the primary blue fill makes the hierarchy immediately legible.

Source: Figma — https://www.figma.com

## When to use

- Giving elements with the same role—links, secondary buttons, or tags—a consistent shape, color, and size.
- Distinguishing clickable controls from static badges so users know what can be pressed.
- Defining Primary, Secondary, and Ghost button hierarchy across a design system.

## When not to use

- Styling links identically to body copy so interactivity disappears.
- Making destructive actions look identical to safe secondary buttons.

## Accessibility

- Do not rely on color alone to signal similarity or difference; pair with borders, underlines, or shape.
- Use consistent semantic elements (button vs link) and focus rings for controls that share the same role.

## Alternatives

- [Von Restorff Effect](von-restorff-effect.md) — Deliberately making one key element stand out from a uniform group.
- [Law of Proximity](law-of-proximity.md) — Expressing grouping through distance rather than shared appearance.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/law-of-similarity)
