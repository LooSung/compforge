# Slider · 슬라이더

- Slug: `slider` · Kind: component · Category: `selection` (Selection controls)
- Summary: Dragging to choose a value.
- Summary (ko): 끌어서 값 고르기
- Compare: [Number Stepper / Slider](../comparisons/number-stepper-slider.md)

A slider picks a value in a range by dragging a handle along a bar. It works well for quickly trying rough values and watching the result, rather than entering an exact number.

## When to use

- Values within a fixed range, such as a price cap, brightness, or volume.
- People change a value and check the result right away.
- The exact number doesn't matter.

## When not to use

- An exact value must be entered (use a number input).
- The range is so wide that one step is too large.
- Setting a minimum and a maximum together (use a range slider).

## Accessibility

- It's a native range input, so the arrows, Page Up/Down, Home/End, and touch all work.
- aria-valuetext reads the value with its unit, such as "35,000 won".
- The current value also shows on screen in an output element.
- The handle is enlarged to 20px so it's easy to grab with a finger.

## Alternatives

- [Range Slider](range-slider.md) — Setting a minimum and a maximum together.
- [Number Stepper](number-stepper.md) — Choosing an exact whole number.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/slider)
