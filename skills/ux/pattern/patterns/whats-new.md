# What's New · 새 기능 소개

- Slug: `whats-new` · Kind: component · Category: `onboarding` (First run)
- Summary: What changed after an update.
- Summary (ko): 업데이트 후 바뀐 점 안내

What's new shows up to three changes in plain words, once, right after an update. After it's closed, a news button shows it again.

## When to use

- Added features that change how things are used.
- Improvements people will welcome.
- Once per version.

## When not to use

- Changes that mean nothing to people, such as a list of bug fixes.
- Only one feature needs announcing (use a coach mark).
- Every time the app opens.

## Accessibility

- Name it with role=dialog and its title.
- On open, focus goes to the OK button.
- Group the items as a list so their number comes across.
- The version is shown in text too.

## Alternatives

- [Coach Mark](coach-mark.md) — Pointing at one changed button.
- [Alert Banner](alert-banner.md) — A short notice at the top of the screen.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/whats-new)
