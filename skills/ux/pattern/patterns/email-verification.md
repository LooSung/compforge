# Email Verification · 이메일 인증 안내

- Slug: `email-verification` · Kind: component · Category: `auth` (Sign-up and sign-in)
- Summary: A waiting screen that says where the email went and how to resend it.
- Summary (ko): 메일을 보낸 곳과 다시 보내기를 알려 주는 대기 화면

Email verification is the screen for waiting on the verification email after sign-up. It says which address it went to and what to check if it doesn't arrive, and lets people resend after a short wait or fix a mistyped address.

## When to use

- Verification is needed after sign-up or an email change.
- Emails may arrive late.
- The address may have been mistyped.

## When not to use

- It can be used right away without verification.
- Text message verification is enough (use an OTP input).
- The code is entered right on the same screen.

## Accessibility

- Resend is disabled during the wait, with the seconds left in the button name.
- The resend result is read with role="status".
- The title and body are connected as the section's name.

## Alternatives

- [OTP Input](otp-input.md) — Receiving a text code instead of an email.
- [Signup Form](signup-form.md) — The earlier step of entering sign-up details.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/email-verification)
