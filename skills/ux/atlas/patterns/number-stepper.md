# Number Stepper · 숫자 입력

- Slug: `number-stepper` · Kind: component · Category: `text-input` (Text input)
- Summary: Adjusting a quantity with − and + buttons.
- Summary (ko): +/- 버튼으로 수량 조절
- Compare: [Number Stepper / Slider](../comparisons/number-stepper-slider.md)

A number stepper changes a small whole number such as a quantity one step at a time with − and + buttons, and accepts typing in the middle box. At the minimum or maximum, the button turns off and says why.

## When to use

- Small whole numbers, such as a cart quantity or the number of people.
- Values most people change only once or twice.
- Values with a fixed minimum and maximum.

## When not to use

- Numbers with a wide range, such as amounts or heights: type them in a text field.
- Choosing a rough value (use a slider).
- Values with decimals.

## Accessibility

- The middle box has role="spinbutton" and announces aria-valuenow, valuemin, and valuemax.
- The up and down arrows change it one step at a time, and a typed value is clamped to the range when focus leaves.
- Button names say what changes, such as "Decrease quantity" and "Increase quantity".
- At the maximum, the button turns off and the reason is written out ("You can buy up to 5").

## Alternatives

- [Text Field](text-field.md) — Typing large numbers directly.
- [Segmented Control](segmented-control.md) — Choosing one of a few options.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/number-stepper)
