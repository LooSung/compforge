# Law of Proximity · 근접성의 법칙

- Slug: `law-of-proximity` · Kind: concept · Category: `ux-laws` (UX laws)
- Summary: Elements placed close together are perceived as a single related group.
- Summary (ko): 가까이 놓인 요소일수록 서로 관련된 하나의 그룹으로 인식된다

A core Gestalt principle: tight spacing inside a group and generous spacing between groups communicates structure immediately without extra borders or dividers.

## Origin

Formulated by the German Gestalt psychology school in the 1920s, showing that objects near one another are perceived as a single group even without drawn borders.

## Example

Keeping each account name, balance, and transfer button close together while leaving wider space between accounts makes every row immediately scannable without divider lines.

Source: Toss — https://toss.im

## When to use

- Pairing labels with inputs or headings with body text using spacing alone.
- Organizing layouts cleanly without overusing borders and divider lines.
- Clarifying boundaries between sections in settings lists and card grids.

## When not to use

- Placing unrelated controls close together simply to fill spare space.
- Using equal spacing inside and between groups so ownership becomes ambiguous.

## Accessibility

- Match visual grouping with semantic HTML associations such as label htmlFor and fieldset/legend.
- Preserve spacing ratios when users zoom to 200% so labels never visually drift toward the wrong input.

## Alternatives

- [Law of Common Region](law-of-common-region.md) — When spacing alone is not enough and a container or background boundary is needed.
- [Law of Similarity](law-of-similarity.md) — Grouping elements across a layout through shared shape or style.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/law-of-proximity)
