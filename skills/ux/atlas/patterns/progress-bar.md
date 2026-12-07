# Progress Bar · 프로그레스 바

- Slug: `progress-bar` · Kind: component · Category: `loading` (Loading)
- Summary: Showing progress when the total amount is known.
- Summary (ko): 완료할 양을 알 때 현재 진행률을 표시
- Compare: [Progress Bar / Step Indicator](../comparisons/progress-bar-step-indicator.md)

A progress bar shows the progress of a task such as a file upload as a continuous bar. When it's done, it shows 100% together with the result.

## When to use

- You show the state of an upload or process whose total amount is known.

## When not to use

- Requests whose current progress can't be measured.

## Accessibility

- Give the native progress element a name, and announce completion in text too.

## Alternatives

- [Spinner](spinner.md) — Short tasks whose progress can't be calculated.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/progress-bar)
