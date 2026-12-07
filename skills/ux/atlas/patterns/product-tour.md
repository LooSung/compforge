# Product Tour · 프로덕트 투어

- Slug: `product-tour` · Kind: component · Category: `onboarding` (First run)
- Summary: Pointing out parts of the screen in several steps.
- Summary (ko): 여러 단계로 화면을 짚어 주기

A product tour lights up and explains the main features of a screen, such as search, filters, and export, one at a time. It shows which step people are on, and they can stop at any time with previous, next, or skip.

## When to use

- The core flow of a work tool used for the first time.
- Three or four features are used together.
- A tour people start themselves.

## When not to use

- Only one button needs pointing out (use a coach mark).
- Long explanations of more than five steps.
- You'd force it to start as soon as people arrive.

## Accessibility

- Each step is role=dialog, named by its title.
- When the step changes, focus moves to the Next button.
- Esc or Skip ends it at once.
- Show progress in text, such as 1 / 3.

## Alternatives

- [Coach Mark](coach-mark.md) — Pointing at just one button.
- [Setup Checklist](setup-checklist.md) — Learning by doing.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/product-tour)
