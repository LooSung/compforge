# Textarea · 텍스트 영역

- Slug: `textarea` · Kind: component · Category: `text-input` (Text input)
- Summary: Grows with its content and shows a character count.
- Summary (ko): 높이 자동 조절과 글자 수 표시
- Compare: [Text Field / Textarea](../comparisons/text-field-textarea.md)

A textarea takes several lines of text, grows to fit what's written, and shows how many characters are left. People can see and edit the whole text without it being trapped in a scroll box.

## When to use

- Text of no fixed length, such as reviews, inquiries, or notes.
- There's a character limit.
- People need to see and edit the whole text at a glance.

## When not to use

- Single-line input (use a text field).
- Long text that needs formatting (use a rich text editor).
- It must not grow endlessly where the screen height is fixed (set a maximum height).

## Accessibility

- The character count connects with aria-describedby, so it's read along with the field on entry.
- Don't make the count a live region, so it isn't read on every keystroke.
- maxLength keeps input within the limit, and past 90% the count signals it with color and numbers.
- Fit the height to the content but hide the resize handle so the layout doesn't break.

## Alternatives

- [Text Field](text-field.md) — Short, single-line input.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/textarea)
