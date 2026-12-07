# Password Strength Meter · 비밀번호 강도 표시

- Slug: `password-strength-meter` · Kind: component · Category: `indicator` (Indicators)
- Summary: Shows the strength of a password with levels and words.
- Summary (ko): 입력한 비밀번호의 강도를 단계와 문구로 안내

A password strength meter shows strength with a four-part bar and words such as weak, fair, and strong while people type, plus one line on how to make it stronger.

## When to use

- Sign-up or password change.
- You want to guide by actual strength rather than rules.
- You give immediate feedback while people type.

## When not to use

- Login screens.
- Whether the rules are met matters more (use the rules list of a password field).
- Strength is calculated only from simple rules (easy to game).

## Accessibility

- Convey strength in words, not color, and announce changes with aria-live.
- The bar is decorative, so it's aria-hidden.
- Show how to improve it in words too.
- Real services calculate the score with an estimator such as zxcvbn.

## Alternatives

- [Password Field](password-field.md) — A rules list and a show button.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/password-strength-meter)
