# Forced Action · 강제 행동

- Slug: `forced-action` · Kind: concept · Category: `dark-patterns` (Dark patterns)
- Summary: Making people do something unrelated before they can do what they came for.
- Summary (ko): 원하는 것을 하려면 상관없는 일을 먼저 하게 만들기

A dark pattern that blocks the content or feature people wanted and only opens it after an unrelated step such as signing up, installing an app or granting a permission. The fair way is to let people do what they came for first and offer extra steps as a choice.

## Origin

It's a type in Harry Brignull's list of deceptive patterns (deceptive.design). The European Data Protection Board's 2022 guidelines also call out designs that force unrelated consent or sign-up.

## When to use

- Deciding when to ask people to sign up, install an app or grant a permission.
- Reviewing app install banners on the mobile web.
- Checking conditions attached to free features.

## When not to use

- Hiding content until people install or sign up.
- Asking for permissions the feature doesn't need.

## Accessibility

- Offer the app in a banner that doesn't cover content and can be closed.
- Before asking for a permission, say in text what it is used for.

## Alternatives

- [Nagging](nagging.md) — The same request appears again and again.
- [Pre-checked Opt-in](pre-checked-opt-in.md) — Consent is collected by default.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/forced-action)
