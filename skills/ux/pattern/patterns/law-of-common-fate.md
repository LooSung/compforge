# Law of Common Fate · 공동 운명의 법칙

- Slug: `law-of-common-fate` · Kind: concept · Category: `ux-laws` (UX laws)
- Summary: Things that move together are seen as one group.
- Summary (ko): 함께 움직이는 것은 한 묶음으로 보인다

A gestalt principle: elements moving in the same direction at the same speed are seen as a group. When several photos are picked up and moved, lifting all the selected ones together shows at once what's being moved.

## Origin

It's the gestalt principle Max Wertheimer described in 1923: dots moving together in the same direction are seen as one group.

## Example

When dragging multiple selected apps on iOS, only the chosen apps lift and move together in the same direction while the rest stay still. Shared motion instantly shows which items belong to the group being moved.

Source: Apple Support — https://support.apple.com

## When to use

- Selecting or moving several items at once.
- Tying values that change together with the same animation.
- Expanding and collapsing groups.

## When not to use

- Moving unrelated elements with the same animation.
- So much movement that it's unclear what belongs together.

## Accessibility

- Don't signal the group by motion alone; state the number selected in text too.
- For people who reduce motion, show the group with an outline instead.

## Alternatives

- [Law of Similarity](law-of-similarity.md) — Grouping things by the same shape or colour.
- [Drag and Drop](drag-and-drop.md) — Building a drag-to-move interaction.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/law-of-common-fate)
