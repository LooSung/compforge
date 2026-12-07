# Signup Form · 회원가입 폼

- Slug: `signup-form` · Kind: component · Category: `auth` (Sign-up and sign-in)
- Summary: Sign-up that flags taken emails and password rules early.
- Summary (ko): 중복 이메일과 비밀번호 규칙을 미리 알려 주는 가입

A signup form creates an account with a name, email, and password. An email that's already registered is flagged as soon as people leave the field, password rules show before typing and tick off as they're met, and entered values stay if submitting fails.

## When to use

- Creating a new account with an email.
- There are password rules.
- You want to prevent duplicate sign-ups early.

## When not to use

- There are so many fields they should be split into steps (use a multi-step form).
- A social account is enough (use social sign-in).
- People could look around before signing up.

## Accessibility

- Tie the rules list to the password field with aria-describedby so it's read.
- Each rule says whether it's met in words, not color.
- The duplicate email notice is read via aria-live.

## Alternatives

- [Multi-step Form](multi-step-form.md) — Splitting many fields into steps.
- [Password Strength Meter](password-strength-meter.md) — Showing password strength as a bar.
- [Terms Agreement](terms-agreement.md) — Getting consent to terms before sign-up.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/signup-form)
