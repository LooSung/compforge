# Label · 라벨

- Slug: `label` · Kind: component · Category: `text-input` (Text input)
- Summary: The name that says what a field is for.
- Summary (ko): 입력칸이 무엇인지 알리는 이름
- Compare: [Placeholder / Label](../comparisons/placeholder-label.md)

A label is a name that always shows above a field or beside a checkbox. Pressing it selects the field, and it stays after a value is typed.

## When to use

- Every field and choice.
- Checkboxes and radios that are small to press.
- Forms where people check what they filled in.

## When not to use

- Naming a value that is only read (use a description list).
- A search box whose button and icon make it clear (keep a hidden name).
- Putting a long explanation in the name.

## Accessibility

- The for of the label is linked to the id of the field (WCAG 1.3.1).
- The visible text and the accessible name are the same (WCAG 2.5.3).
- The name is part of the press area, so a small checkbox is easy to press.

## Alternatives

- [Floating Label](floating-label.md) — Putting the name inside the field in a tight form.
- [Placeholder](placeholder.md) — Showing the format as an example.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/label)
