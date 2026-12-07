# Required and Optional Marks · 필수·선택 표시

- Slug: `required-mark` · Kind: component · Category: `text-input` (Text input)
- Summary: Telling must-fill fields from skippable ones.
- Summary (ko): 꼭 채울 칸과 비워도 될 칸을 구분
- Compare: [Required / Optional](../comparisons/required-optional.md)

Required and optional marks put "(required)" or "(optional)" beside a field name to say which must be filled. A required field left empty gets focus and says what to fix.

## When to use

- Forms that mix required and optional fields.
- Saying an optional field can be skipped.
- Forms people want to finish fast, like sign-up and orders.

## When not to use

- Every field is required, so one note is enough.
- Only an asterisk with no explanation.
- Requiring information that is not needed.

## Accessibility

- "(required)" is text in the label, not only color or an asterisk (WCAG 1.4.1).
- The input also has required, so screen readers say it.
- An empty field is marked with aria-invalid and error text, and gets focus (WCAG 3.3.1).

## Alternatives

- [Helper Text](helper-text.md) — Explaining the rule for a field.
- [Error Summary](error-summary.md) — Gathering several errors in one place.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/required-mark)
