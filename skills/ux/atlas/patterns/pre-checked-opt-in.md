# Pre-checked Opt-in · 미리 체크된 동의

- Slug: `pre-checked-opt-in` · Kind: concept · Category: `dark-patterns` (Dark patterns)
- Summary: Turning on marketing consent by default.
- Summary (ko): 마케팅 동의를 기본으로 켜 두기

A pre-checked opt-in checks optional consent such as marketing messages in advance, so people who don't notice are treated as having agreed. Privacy laws often require people to turn optional consent on themselves.

## Origin

Harry Brignull listed it as a dark pattern type in 2010. Since 2018, the EU General Data Protection Regulation (GDPR) has also ruled that pre-ticked boxes do not count as valid consent.

## When to use

- You review the consent items on sign-up or checkout forms.
- You set the standard for telling required from optional consent.
- You explain the effect of defaults.

## When not to use

- You want optional consent turned on in advance.
- You'd mix required and optional consent in the same style.
- You'd make the consent terms impossible to read.

## Accessibility

- Mark each checkbox [Required] or [Optional] in text.
- Optional consent starts unchecked.
- A label makes the whole sentence clickable.
- The consent terms can be opened and read.

## Alternatives

- [Terms Agreement](terms-agreement.md) — A consent screen that separates required and optional.
- [Default Effect](default-effect.md) — How defaults influence choices.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/pre-checked-opt-in)
