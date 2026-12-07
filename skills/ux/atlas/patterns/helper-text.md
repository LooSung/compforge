# Helper Text · 안내 문구

- Slug: `helper-text` · Kind: component · Category: `text-input` (Text input)
- Summary: A note that stays under the field.
- Summary (ko): 입력칸 아래에 남아 있는 설명
- Compare: [Helper Text / Error Message](../comparisons/helper-text-error-message.md)

Helper text keeps the rule or reason for a field in view below it. Unlike a placeholder, it does not vanish when people type, so the rule can be checked again while writing.

## When to use

- There are rules to follow, such as for a password.
- People need to know why it is asked.
- Several formats could be meant.

## When not to use

- The label alone is enough.
- Saying what to fix after a mistake (use an inline error).
- The rules run to several lines.

## Accessibility

- It is linked with aria-describedby, so it is read after the label on entering the field.
- It stays after people type (WCAG 3.3.2).
- Text contrast is at least 4.5:1 (WCAG 1.4.3).

## Alternatives

- [Inline Validation](inline-validation.md) — Pointing out a wrong value.
- [Text Field](text-field.md) — Having label, hint and error in one.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/helper-text)
