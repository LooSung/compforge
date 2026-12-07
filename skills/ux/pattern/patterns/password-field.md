# Password Field · 비밀번호 입력

- Slug: `password-field` · Kind: component · Category: `text-input` (Text input)
- Summary: Show and hide, with rule checks.
- Summary (ko): 보기/숨기기와 규칙 확인
- Compare: [Clear / Show Password](../comparisons/clear-show-password.md), [Password / OTP](../comparisons/password-otp.md)

A password field hides what's typed but lets people check it with an eye icon, and ticks off each rule as they type. People find problems before they submit, not after.

## When to use

- Sign-up or password change screens.
- There are rules such as length, digits, or symbols.
- People need a way to check for typos on a phone.

## When not to use

- A rules list on the login screen (the password was already chosen, so no rules are needed).
- You only take a few digits, like a PIN (use an OTP input).
- Passkeys or email links can replace passwords.

## Accessibility

- The show button announces its state with aria-pressed and keeps its name ("Show password").
- The rules list connects to the input with aria-describedby and says whether each rule is met in words, not color.
- autocomplete="new-password" lets password managers suggest a new password.
- Don't block pasting.

## Alternatives

- [Text Field](text-field.md) — Ordinary input that doesn't need hiding.
- [OTP Input](otp-input.md) — Short numeric codes.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/password-field)
