# Floating Formatting Toolbar · 서식 툴바

- Slug: `formatting-toolbar` · Kind: component · Category: `text-input` (Text input)
- Summary: A floating toolbar that appears beside selected text for quick styling.
- Summary (ko): 텍스트를 선택할 때 바로 위에 나타나 굵게·기울임·코드 서식을 적용하는 툴바

Floating formatting toolbar (bubble menu) reveals compact toggles like bold, italic, and code only when text is selected, keeping the writing surface uncluttered.

## When to use

- Keeping a writing surface clean by showing formatting buttons only when text is selected.
- Offering 3 to 6 frequent inline formats such as bold, italic, code, and links.
- Minimizing pointer travel so writers stay focused on the paragraph they are editing.

## When not to use

- Full word processors that expose dozens of formatting and table controls at once.
- Mobile views where a floating bar collides with the OS copy/paste callout (use a docked bottom bar instead).

## Accessibility

- Mark the container with role="toolbar" and a clear aria-label.
- Use aria-pressed on each toggle button and full names like "Bold" or "Italic" instead of bare letters.
- Ensure keyboard users can reach and toggle formatting controls without relying solely on mouse selection.

## Alternatives

- [Textarea](textarea.md) — Plain multi-line text input without formatting controls.
- [Inline AI](inline-ai.md) — Opening AI rewrite commands instead of text styling controls.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/formatting-toolbar)
