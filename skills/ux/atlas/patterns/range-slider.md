# Range Slider · 범위 슬라이더

- Slug: `range-slider` · Kind: component · Category: `selection` (Selection controls)
- Summary: Choosing a minimum and a maximum together.
- Summary (ko): 최솟값과 최댓값 함께 고르기

A range slider sets a minimum and a maximum with two handles on one bar. It's for filters by range, such as a price band or a period.

## When to use

- Filters by range, such as a price band, area, or period.
- People quickly try rough ranges and watch the results.
- Both ends of the range are fixed.

## When not to use

- An exact range must be entered (use two number fields).
- Only one end needs setting (use a slider).
- The range is so wide that handles are hard to adjust.

## Accessibility

- Each handle is its own range input, so each can be moved with the keyboard.
- Names distinguish "Minimum price" from "Maximum price", and aria-valuetext reads the unit.
- The handles can't pass each other, so the range never flips.
- The current range is also shown in words.

## Alternatives

- [Slider](slider.md) — Setting only one value.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/range-slider)
