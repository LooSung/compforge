# Placeholder · 플레이스홀더

- Slug: `placeholder` · Kind: component · Category: `text-input` (Text input)
- Summary: A short example inside an empty field.
- Summary (ko): 빈 입력칸에 보이는 짧은 예시
- Compare: [Placeholder / Label](../comparisons/placeholder-label.md)

A placeholder shows in faint text how to fill an empty field. It goes away once something is typed, so the name of the field stays above it as a label.

## When to use

- Showing the format of a phone number or address.
- Saying what a search box can find.
- The field can be filled even if the example is missed.

## When not to use

- Standing in for a label.
- Rules people need to see while typing.
- The example looks like a value that is already there.

## Accessibility

- A label is linked as well, so the placeholder is never the only name (WCAG 3.3.2).
- The example text has a contrast of at least 4.5:1 (WCAG 1.4.3).
- It starts with "e.g." so it is not mistaken for a typed value.

## Alternatives

- [Label](label.md) — Keeping the name of the field in view.
- [Helper Text](helper-text.md) — Keeping the rule of the field in view.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/placeholder)
