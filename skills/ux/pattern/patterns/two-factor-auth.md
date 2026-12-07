# Two-Factor Auth · 2단계 인증

- Slug: `two-factor-auth` · Kind: component · Category: `auth` (Sign-up and sign-in)
- Summary: Checking once more with a one-time code after the password.
- Summary (ko): 비밀번호 다음에 일회용 코드로 한 번 더 확인

Two-factor authentication asks for a code sent to the phone after the password. A code from a text message fills itself in, a wrong code shows the attempts left, and a backup code gets people in if they lose their phone.

## When to use

- Accounts where protection matters, such as payments or personal data.
- Signing in on a new device.
- Changing security settings.

## When not to use

- Low-risk actions where asking every time is too much.
- You'd rely on a single phone with no backup method.
- You wouldn't say the code's length and format.

## Accessibility

- Set autocomplete="one-time-code" and inputmode="numeric".
- Errors and remaining attempts are read with role="alert".
- Switching to a backup code changes the guidance text and the field's name together.

## Alternatives

- [OTP Input](otp-input.md) — Using just the code fields.
- [Login Form](login-form.md) — The password step before.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/two-factor-auth)
