# Password Reset · 비밀번호 재설정

- Slug: `password-reset` · Kind: component · Category: `auth` (Sign-up and sign-in)
- Summary: A reset request that doesn't reveal who has an account.
- Summary (ko): 가입 여부를 드러내지 않는 재설정 요청

Password reset sends a reset link to the registered email. An unregistered address gets the same reply, so this screen can't be used to find out who's a member. It also says how long the link is valid.

## When to use

- People who forgot their password change it themselves.
- Identity can be confirmed by email.
- It continues from Forgot password on the login screen.

## When not to use

- Internal tools where revealing whether an account exists is acceptable (though avoiding it is usually safer).
- Login methods without passwords.
- It can only be changed through customer support.

## Accessibility

- Format errors are tied to the field with aria-invalid and aria-describedby.
- The after-sending screen is read with role="status".
- Set autocomplete="email".

## Alternatives

- [Login Form](login-form.md) — Signing in again after the reset.
- [Email Verification](email-verification.md) — The screen for waiting after the email is sent.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/password-reset)
