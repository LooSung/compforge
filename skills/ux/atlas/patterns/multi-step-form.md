# Multi-step Form · 단계형 폼

- Slug: `multi-step-form` · Kind: component · Category: `text-input` (Text input)
- Summary: Splitting a long form into steps.
- Summary (ko): 긴 폼을 여러 단계로 나누기

A multi-step form splits a long form into steps by topic, with a progress indicator and previous and next buttons. People see less at once, and they review their answers before submitting at the end.

## When to use

- Forms with many fields, such as orders, sign-up, or applications.
- The next step depends on earlier answers.
- People must review everything once before submitting.

## When not to use

- Forms with only a few fields (one screen is faster).
- Settings screens edited in any order (use tabs or sections).
- People often need to skip steps.

## Accessibility

- The progress list marks the current step with aria-current="step" and also shows "Step 2 of 3" in words.
- When the step changes, move focus to the new step's heading so people hear where they are.
- Going back keeps the values people entered.
- The next button submits a form, so Enter also advances, and only after the step passes validation.

## Alternatives

- [Tabs](tabs.md) — Settings people move between in any order.
- [Error Summary](error-summary.md) — Gathering errors on a one-screen form.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/multi-step-form)
