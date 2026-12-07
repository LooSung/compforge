# Passkey Login · 패스키 로그인

- Slug: `passkey-login` · Kind: component · Category: `auth` (Sign-up and sign-in)
- Summary: Signing in without a password using a passkey and device biometrics.
- Summary (ko): 비밀번호 대신 기기의 생체 인증과 패스키로 안전하게 로그인하는 화면

Passkey login authenticates users via WebAuthn and device biometrics like Face ID or Touch ID, while keeping a clear fallback path to password sign-in when needed.

## When to use

- Reducing password friction and phishing risk with device biometrics such as Face ID or Touch ID.
- Speeding up returning sign-ins in modern WebAuthn-capable browsers and mobile apps.
- Providing strong cryptographic authentication without a separate two-factor code step.

## When not to use

- Offering passkey sign-in with no fallback (password or magic link) for shared or unsupported devices.
- Requiring passkey login on first visit before a user has registered one.

## Accessibility

- Disable the trigger button while verifying and update its text to reflect progress.
- Keep an explicit fallback sign-in option visible for canceled prompts or unsupported devices.
- Announce authentication success or fallback transitions with role="status".

## Alternatives

- [Login Form](login-form.md) — Standard email and password authentication.
- [Magic Link](magic-link.md) — Passwordless sign-in via email without prior device registration.
- [Two-Factor Auth](two-factor-auth.md) — Adding a second verification step after a password.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/passkey-login)
