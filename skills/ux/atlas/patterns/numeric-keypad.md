# Numeric Keypad · 숫자 키패드

- Slug: `numeric-keypad` · Kind: component · Category: `text-input` (Text input)
- Summary: Big number buttons on the screen.
- Summary (ko): 화면 안에 둔 큰 숫자 버튼
- Compare: [Numeric Keypad / Keyboard](../comparisons/numeric-keypad-keyboard.md)

A numeric keypad puts big buttons from 0 to 9 on the screen. The device keyboard never covers it, so the value and the next button stay in the same place.

## When to use

- Only numbers are typed, like amounts and PINs.
- Big buttons for one hand.
- Devices with no keyboard, like kiosks.

## When not to use

- Letters are typed too.
- A form with many fields (use inputmode="numeric").
- A small screen where the value would be covered.

## Accessibility

- The keypad is a role="group" with a name.
- Number keys and Backspace type the same value (WCAG 2.1.1).
- The current value is announced with role="status".

## Alternatives

- [Number Stepper](number-stepper.md) — Changing an amount one step at a time.
- [OTP Input](otp-input.md) — Typing a code sent by text.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/numeric-keypad)
