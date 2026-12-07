# Magic Link · 매직 링크

- Slug: `magic-link` · Kind: component · Category: `auth` (Sign-up and sign-in)
- Summary: Signing in with a one-time email link instead of a password.
- Summary (ko): 비밀번호 대신 이메일로 보낸 일회용 링크를 눌러 로그인하는 방식

Magic link lets users enter their email to receive a time-limited sign-in link, followed by a confirmation screen that shows the address and lets them fix typos.

## When to use

- Letting users sign in with a single email link without remembering or resetting passwords.
- Infrequently visited services or invite-driven collaboration tools.
- Eliminating password reuse and credential stuffing risks.

## When not to use

- Enterprise inboxes where link scanners pre-fetch URLs and invalidate single-use tokens (pair with an OTP code).
- High-frequency daily logins where switching to an email client every time adds friction.

## Accessibility

- Pair the email input with a visible label and autoComplete="email".
- After sending, announce the target address and link expiration with role="status" and offer an option to change the email.
- Connect validation errors with aria-invalid, aria-describedby, and role="alert".

## Alternatives

- [Passkey Login](passkey-login.md) — Signing in immediately with device biometrics without opening email.
- [Email Verification](email-verification.md) — Verifying address ownership after signup.
- [Login Form](login-form.md) — Traditional email and password sign-in.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/magic-link)
