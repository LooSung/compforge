# Login Form · 로그인 폼

- Slug: `login-form` · Kind: component · Category: `auth` (Sign-up and sign-in)
- Summary: Signing in with an email and password.
- Summary (ko): 이메일과 비밀번호로 들어오기

A login form signs people in with an email and password. A wrong attempt gets a single message that doesn't reveal which field was wrong, and show password, stay signed in, and forgot password sit together.

## When to use

- People sign in to an account with an email or username.
- Password managers should be able to fill it.
- Returning users should get in quickly.

## When not to use

- Services that sign up only with social accounts (use social sign-in).
- You'd block features that work without signing in.
- You'd push newcomers to sign in before signing up.

## Accessibility

- Set autocomplete to username and current-password so password managers can fill them.
- Errors are read with role="alert", and both fields are tied to them with aria-invalid and aria-describedby.
- Show password is a button with aria-pressed.

## Alternatives

- [Social Sign-in](social-sign-in.md) — Getting in directly with an outside account.
- [Password Field](password-field.md) — Using just the password field.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/login-form)
