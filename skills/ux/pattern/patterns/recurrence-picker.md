# Recurrence Picker · 반복 설정

- Slug: `recurrence-picker` · Kind: component · Category: `special-input` (Special input)
- Summary: Setting how often, on which days, and until when something repeats.
- Summary (ko): 반복 주기와 요일, 종료 조건을 설정

A recurrence picker splits how often, on which weekdays, and until when an event repeats into separate choices, and states the resulting rule as one sentence so even complex rules can be read and checked.

## When to use

- Recurring events, subscriptions, or reminder intervals.
- Several weekdays need to be chosen.
- An end condition is needed.

## When not to use

- A few choices such as daily or weekly are enough (one select will do).
- The rules are very complex (keep them in advanced settings).
- One-time events.

## Accessibility

- Weekdays are a set of aria-pressed buttons, shown only for weekly repeats.
- The end condition is a fieldset of radios, with a separate name for the count input.
- State the rule as a sentence and announce it with aria-live whenever it changes.
- The interval is chosen with a native select.

## Alternatives

- [Select](select.md) — A few fixed intervals.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/recurrence-picker)
