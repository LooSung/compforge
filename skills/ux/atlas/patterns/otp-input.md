# OTP Input · 인증번호 입력

- Slug: `otp-input` · Kind: component · Category: `text-input` (Text input)
- Summary: A code input split into boxes.
- Summary (ko): 칸이 나뉜 코드 입력
- Compare: [Password / OTP](../comparisons/password-otp.md)

An OTP input takes a short numeric code from a text message or email, one digit per box. Typing moves to the next box, and pasting or SMS autofill fills them all at once.

## When to use

- Codes with a fixed number of digits, such as phone or two-factor verification.
- You let people fill in a code from a text message with autofill.
- Showing how many digits are left would help.

## When not to use

- Codes without a fixed length (use a text field).
- Long keys that mix in letters (paste into a text field).
- Passwords (use a password field).

## Accessibility

- Group the boxes with role="group", and give each a name such as "Verification code digit 1 of 6".
- Put autocomplete="one-time-code" on the first box so SMS autofill works.
- inputmode="numeric" opens the number pad, and anything other than digits is ignored.
- Backspace moves to the previous box, the arrows move between boxes, and the result is announced with role="status".

## Alternatives

- [Text Field](text-field.md) — Taking the code in one field with inputmode=numeric.
- [Input Mask](input-mask.md) — Long numbers with separators.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/otp-input)
