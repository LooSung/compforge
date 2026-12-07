# Law of Common Region · 공통 영역의 법칙

- Slug: `law-of-common-region` · Kind: concept · Category: `ux-laws` (UX laws)
- Summary: Elements sharing a bounded area or surface are perceived as grouped.
- Summary (ko): 같은 테두리나 배경 영역 안에 담긴 요소들은 하나의 그룹으로 인식된다

Wrapping related content in a subtle border or card background cleanly separates dense information blocks like shipping details and payment totals.

## Origin

Added to Gestalt theory by Stephen Palmer in 1992, showing that a shared boundary groups elements even more strongly than proximity alone.

## Example

Placing place hours and walking directions inside separate white cards lets dense map sheets stay scannable so users know right away which details belong together.

Source: Naver Map — https://map.naver.com

## When to use

- Separating distinct information blocks in checkout summaries, dashboards, or settings screens.
- Adding a subtle border or surface tint when spacing alone feels ambiguous in dense layouts.
- Clarifying that a title, metadata, and action belong to the same card.

## When not to use

- Nesting boxes inside boxes until visual borders create clutter.
- Simple layouts where whitespace alone (Law of Proximity) already separates groups cleanly.

## Accessibility

- Back visual containers with semantic section or article landmarks and headings so screen readers perceive the same groups.
- Include subtle borders when relying on background tints so boundaries survive forced-colors mode.

## Alternatives

- [Law of Proximity](law-of-proximity.md) — Grouping items with whitespace without adding borders.
- [Card](card.md) — Implementing the common-region principle as a reusable UI component.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/law-of-common-region)
