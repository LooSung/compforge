# Setup Checklist · 설정 체크리스트

- Slug: `setup-checklist` · Kind: component · Category: `onboarding` (First run)
- Summary: A first to-do list with progress.
- Summary (ko): 처음 할 일 목록과 진행률

A setup checklist shows the first things to do as a list of about four items with a progress bar. Each item has a button to start it, and finished items are checked in place so the list doesn't shift.

## When to use

- Settings worth doing once at the start, such as a profile or team invites.
- Tools learned fastest by doing.
- It can sit on one side of the home screen.

## When not to use

- Sign-up procedures that must follow an order (use a step indicator).
- There are more than ten tasks.
- You'd keep it after everything is done.

## Accessibility

- Show progress both with a progress element and as numbers (2 / 4).
- Finished items are struck through and announced as done to screen readers.
- The check circles are decorative, so they're aria-hidden.
- When everything is done, announce it with role=status.

## Alternatives

- [Stepper / Step Indicator](stepper.md) — Procedures with a fixed order.
- [Progress Bar](progress-bar.md) — Showing progress only.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/setup-checklist)
