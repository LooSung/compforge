# Secure Keypad · 보안 키패드

- Slug: `secure-keypad` · Kind: component · Category: `finance` (Money and verification)
- Summary: Shuffle the digits so the spots tapped give the password away.
- Summary (ko): 숫자 배열을 섞어 누른 위치로 비밀번호를 알 수 없게

A keypad with its digits and blank keys in a shuffled order. The spots someone taps say nothing about the password, and a shuffle button lays the digits out again.

## When to use

- Taking digits whose tap positions must not leak, such as an account password.
- Keeping the password safe from someone looking over a shoulder or a screen recording.
- Banking screens where rules call for a randomized keypad.

## When not to use

- Quick, frequent checks (a moving layout never becomes muscle memory).
- Numbers that are not secret (use a number input).
- Relying on it alone on screens many screen reader users visit.

## Accessibility

- Buttons are named by their digit, so a screen reader can still find them after a shuffle.
- Blank keys are hidden so they are not read.
- Announce the digits entered in words, such as "2 of 4 digits entered".

## Alternatives

- [PIN Pad](pin-pad.md) — Taking a frequent check quickly.
- [OTP Input](otp-input.md) — Taking a code that is used once and thrown away.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/secure-keypad)
