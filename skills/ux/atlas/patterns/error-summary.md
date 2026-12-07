# Error Summary · 오류 요약

- Slug: `error-summary` · Kind: component · Category: `feedback` (Notifications and feedback)
- Summary: A list of errors above the form, with links to each field.
- Summary (ko): 폼 위에 모은 오류 목록과 바로가기

An error summary gathers everything to fix above a form that failed to submit. People see how many things went wrong, and each item jumps to its field.

## When to use

- A long form where errors may be off screen.
- A form validated all at once after pressing submit.
- Screen reader users need to hear the number and location of errors at once.

## When not to use

- A short form with one or two fields (inline errors beside the fields are enough).
- You validate in real time while people type.
- It's a server error unrelated to the form (use an alert banner).

## Accessibility

- When the summary appears, move focus to it and read the number of errors at once with role="alert".
- Put the count in the title ("Check 2 fields") so people learn first what to do.
- Each item links to its field and moves focus into the input, not just the scroll position.
- Connect inline errors to the fields with aria-invalid and aria-describedby, using the same words as the summary.

## Alternatives

- [Inline Validation](inline-validation.md) — Reporting errors one by one right under each field. Using it together with an error summary is the default.
- [Alert Banner](alert-banner.md) — A page-level problem unrelated to specific fields.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/error-summary)
