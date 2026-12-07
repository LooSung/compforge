# Radio Card · 선택 카드

- Slug: `radio-card` · Kind: component · Category: `selection` (Selection controls)
- Summary: Pick one of a few cards that each carry details.
- Summary (ko): 설명이 붙은 카드 중 하나를 고르는 선택지

Radio cards lay out a few cards with prices or perks side by side and let people pick one. The whole card is the target, and the picked card shows a border and a check.

## When to use

- Comparing and picking one of two to four options, such as plans or billing periods.
- Each option needs details such as the price or perks.
- Placing options side by side to compare at a glance.

## When not to use

- More than five options (use a radio group or a select).
- The name alone is enough to choose (use a segmented control).
- Several can be picked together (use checkboxes).

## Accessibility

- Each card hides a real radio input, so arrow keys pick options.
- A fieldset and legend say what is being chosen.
- Show the picked state with both the border colour and the check, not colour alone.

## Alternatives

- [Radio Group](radio-group.md) — Stacking options vertically with long descriptions.
- [Pricing Plan Comparison](pricing-plan-comparison.md) — Comparing features in detail in a table.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/radio-card)
