# Privacy Settings · 공개 범위 설정

- Slug: `privacy-settings` · Kind: component · Category: `settings` (Settings and permissions)
- Summary: Settings that say who sees what at each level and let you get your data.
- Summary (ko): 공개 범위마다 누가 보는지 적고 내 데이터를 받게 하는 설정
- Compare: [Save Draft / Publish](../comparisons/save-draft-publish.md)

Privacy settings describe in one line who can actually see a profile for each visibility choice. Detailed switches such as appearing in search sit alongside a button to request a copy of your data.

## When to use

- Profiles or posts can be seen by others.
- People must be given choices about how their data is handled.
- People must be able to download their data.

## When not to use

- Personal services with no visibility settings.
- You'd list option names without saying what they mean.
- You'd pre-check the public options (see pre-checked opt-in).

## Accessibility

- Visibility choices are radio buttons whose descriptions are read through aria-describedby.
- Detailed settings use role="switch".
- The request result is read with role="status".

## Alternatives

- [Pre-checked Opt-in](pre-checked-opt-in.md) — The dark pattern of pre-checking consent.
- [Settings List](settings-list.md) — A few switches are enough.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/privacy-settings)
