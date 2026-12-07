# Stepper / Step Indicator · 스테퍼

- Slug: `stepper` · Kind: component · Category: `navigation` (Navigation)
- Summary: Shows the current step and finished steps in a multi-step flow.
- Summary (ko): 단계형 흐름에서 현재 단계와 완료한 단계 표시
- Compare: [Progress Bar / Step Indicator](../comparisons/progress-bar-step-indicator.md)

A stepper shows all the steps of an ordered flow such as sign-up or checkout, where people are, and what they've finished. Knowing how many steps are left makes it easier to see it through.

## When to use

- Flows with fixed steps, such as checkout, sign-up, or applications.
- There are three to five steps.
- You want to tell people up front how many steps are left.

## When not to use

- There are many steps or they change (use a progress bar).
- Settings people move between in any order (use tabs).
- A form that fits on one screen.

## Accessibility

- Convey the order with an ol list, and mark the current step with aria-current="step".
- Finished steps show a check and read visually hidden "(done)" text.
- Numbers and connecting lines are decorative, so they're aria-hidden.
- Always show the step names as text.

## Alternatives

- [Multi-step Form](multi-step-form.md) — Handling input and progress together.
- [Progress Bar](progress-bar.md) — Showing a share instead of steps.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/stepper)
