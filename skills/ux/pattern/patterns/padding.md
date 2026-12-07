# Padding · 패딩

- Slug: `padding` · Kind: concept · Category: `spacing` (Spacing)
- Summary: The space between a box's edge and its content.
- Summary (ko): 테두리와 내용 사이의 안쪽 여백

Padding is the space between the edge of a box and what is inside it. Too little makes text stick to the edge; too much makes the box look large for its content.

## When to use

- Boxes with a border or background, such as cards, buttons and fields.
- Making the pressable area larger.
- Showing that content belongs to its box.

## When not to use

- Space between boxes (use margin).
- Text with no background or border (the padding is invisible).
- Keeping large padding on narrow screens.

## Accessibility

- Heights are not fixed, so larger text is not cut off.
- With padding, buttons reach at least 24px, ideally 44px.

## Alternatives

- [Margin](margin.md) — Space outside the box.
- [Section Spacing](section-spacing.md) — Space between large groups.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/padding)
