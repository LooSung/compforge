# Text Field · 텍스트 필드

- Slug: `text-field` · Kind: component · Category: `text-input` (Text input)
- Summary: A basic input with a label, a hint, an error, and a required mark.
- Summary (ko): 라벨, 안내, 오류, 필수 여부를 갖춘 기본 입력
- Compare: [Text Field / Textarea](../comparisons/text-field-textarea.md)

A text field takes a single line of text. It bundles an always-visible label, a format hint, an error message for wrong input, and whether it's required, so every form uses it the same way.

## When to use

- You take short text such as a name, nickname, or address.
- The input format should be explained in advance.
- You validate on submit and show errors next to the field.

## When not to use

- Multi-line text (use a textarea).
- Choosing among fixed options (use a selection control).
- Numbers with a fixed format (use an input mask).

## Accessibility

- The label is always visible as a label element, not a placeholder.
- The hint and the error connect to the input with aria-describedby, and aria-invalid turns on when there's an error.
- Say whether it's required with the word "(required)", not an asterisk alone.
- Once an error appears, re-check while people type so it disappears as soon as it's fixed.

## Alternatives

- [Textarea](textarea.md) — Multi-line text.
- [Floating Label](floating-label.md) — Space is tight and the label must sit inside the field.
- [Inline Validation](inline-validation.md) — Validating right away while people type.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/text-field)
