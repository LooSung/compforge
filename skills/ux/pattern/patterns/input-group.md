# Input Group · 단위 붙은 입력

- Slug: `input-group` · Kind: component · Category: `text-input` (Text input)
- Summary: An input with a unit or a button attached, such as won or kg.
- Summary (ko): 원, kg 같은 단위나 앞뒤 버튼이 붙은 입력

An input group attaches a unit, fixed text or a button before or after the field and shows them as one block. People type only the number, and the attached part is not part of the value.

## When to use

- Taking a number with a fixed unit, such as a price or a weight.
- Adding a part that never changes, such as https:// before an address.
- Showing a button that belongs to the input (copy, show) as one block.

## When not to use

- People must choose the unit (offer a unit choice separately).
- The attached part is long and squeezes the field.
- The attached parts must be saved as part of the value.

## Accessibility

- The unit is tied to the input with aria-describedby, so it is read along, such as "12,000, won".
- Number inputs get inputMode so phones show a number keypad.
- Draw the focus ring around the whole field, not the attached part.

## Alternatives

- [Input Mask](input-mask.md) — Fitting each position to a format, such as a phone number.
- [Number Stepper](number-stepper.md) — Raising or lowering a small number one step at a time.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/input-group)
