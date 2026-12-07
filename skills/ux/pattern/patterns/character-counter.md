# Character Counter · 글자 수 표시

- Slug: `character-counter` · Kind: component · Category: `text-input` (Text input)
- Summary: The current length beside the limit.
- Summary (ko): 지금 쓴 길이와 한도를 함께 표시
- Compare: [Character Counter / Max Length](../comparisons/character-counter-max-length.md)

A character counter shows how much is typed and the limit below a field. Going over does not block typing; it says how many characters to cut, so people can trim at the end.

## When to use

- Reviews and bios with a length limit.
- Writing that can be trimmed afterwards.
- Pasted text that should not be cut off.

## When not to use

- Names and phone numbers that never reach the limit.
- The limit must never be passed (use max length).
- Free writing with no limit.

## Accessibility

- The count is linked with aria-describedby, so it is read when the field gets focus.
- It is not read on every key; role="status" speaks only when the limit is passed.
- Passing the limit shows text with how many to cut, not only color (WCAG 1.4.1).

## Alternatives

- [Max Length](max-length.md) — Stopping input at the limit.
- [Textarea](textarea.md) — Writing several lines.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/character-counter)
