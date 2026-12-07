# Social Sign-in · 간편 로그인

- Slug: `social-sign-in` · Kind: component · Category: `onboarding` (First run)
- Summary: Signing up and signing in with an outside account.
- Summary (ko): 외부 계정으로 바로 가입하고 로그인

Social sign-in is a set of buttons for signing up and signing in at once with an account people already have. Each button names its account in words, and only the pressed one shows it's connecting while the rest wait, so nothing starts twice.

## When to use

- The start screen of a service that wants fewer sign-up steps.
- The accounts your audience uses are well known.
- Email sign-up can sit alongside.

## When not to use

- You'd request many permissions without needing the outside account's data.
- There are more than five buttons.
- Work tools that use company accounts only (use a single SSO button).

## Accessibility

- Put the account name in text in each button name so they aren't told apart by logo alone.
- The connecting button is marked aria-busy and the rest disabled.
- The logo placeholders are decorative, so they're aria-hidden.
- Buttons are 44px tall so they're easy to press.

## Alternatives

- [Terms Agreement](terms-agreement.md) — The step after sign-up.
- [Loading Button](loading-button.md) — The in-progress state of a single button.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/social-sign-in)
