# Clear Button · 지우기 버튼

- Slug: `clear-button` · Kind: component · Category: `text-input` (Text input)
- Summary: Emptying a field in one press.
- Summary (ko): 입력한 값을 한 번에 비우기
- Compare: [Clear / Show Password](../comparisons/clear-show-password.md)

A clear button is an X at the end of a filled field that empties it in one press. Focus stays in the field, so people can type again right away.

## When to use

- Values that change often, like search terms.
- Deleting a long value on a phone.
- Replacing a value that was filled in.

## When not to use

- A slip could lose a long text.
- The field is empty (hide the button).
- Another button, like show password, sits at the end.

## Accessibility

- The name of the button says what it clears, like "Clear product name".
- Focus moves to the field after clearing (WCAG 2.4.3).
- The press area is at least 24px (WCAG 2.5.8).

## Alternatives

- [Search Field](search-field.md) — Typing a search term and finding results.
- [Undo](undo.md) — Bringing back a cleared value.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/clear-button)
