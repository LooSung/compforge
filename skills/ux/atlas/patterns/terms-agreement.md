# Terms Agreement · 약관 동의

- Slug: `terms-agreement` · Kind: component · Category: `onboarding` (First run)
- Summary: A consent screen that separates required and optional terms.
- Summary (ko): 필수와 선택 약관을 구분하는 동의 화면

A terms agreement lists required and optional terms under Agree to all, and people can continue only after checking every required one. Checking some shows Agree to all in an in-between state, and each term can be opened to read.

## When to use

- Consent must legally be obtained at sign-up.
- Required and optional terms are mixed.
- The full terms can be opened right away.

## When not to use

- You'd pre-check optional terms.
- There's only one set of terms (a one-line consent sentence).
- You'd mix required and optional terms in the same style.

## Accessibility

- When only some are checked, Agree to all shows the mixed state as indeterminate.
- Required and optional are labeled in words, not left to color.
- View buttons include the name of the terms.
- The next button stays disabled until all required terms are chosen.

## Alternatives

- [Checkbox](checkbox.md) — A single consent item.
- [Social Sign-in](social-sign-in.md) — Choosing how to sign up before consenting.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/terms-agreement)
