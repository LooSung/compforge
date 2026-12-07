# PIN Pad · 간편 비밀번호

- Slug: `pin-pad` · Kind: component · Category: `finance` (Money and verification)
- Summary: Confirm who you are quickly with a few digits.
- Summary (ko): 숫자 몇 자리로 빠르게 본인을 확인

A check where tapping six digits on an on-screen keypad fills a row of dots. It asks for a short code instead of a long password for frequent checks such as transfers and payments.

## When to use

- Asking for a short code instead of a password for frequent checks such as transfers and payments.
- Unlocking the app quickly when someone comes back to it.
- A fallback when biometric sign-in does not work.

## When not to use

- First sign-in or account recovery (use a password or identity check).
- Screens used only with a real keyboard, such as desktop web.
- Granting powers too large for six digits to guard.

## Accessibility

- The dots are decorative and hidden; progress is announced in words, such as "3 of 6 digits entered".
- Give the delete button a name that is read, not ⌫.
- After a wrong code, say in words how many tries are left.

## Alternatives

- [OTP Input](otp-input.md) — Taking a code sent by text message.
- [Secure Keypad](secure-keypad.md) — The spots tapped must give nothing away.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/pin-pad)
