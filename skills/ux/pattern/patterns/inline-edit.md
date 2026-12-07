# Inline Edit · 인라인 편집

- Slug: `inline-edit` · Kind: component · Category: `text-input` (Text input)
- Summary: Clicking text to edit and save it right in place.
- Summary (ko): 텍스트를 눌러 별도 화면 없이 그 자리에서 바로 수정하고 저장하는 입력
- Compare: [Edit / Compose](../comparisons/edit-compose.md)

Inline edit displays a clean text label until activated, then swaps into an input where users press Enter to save or Escape to revert without opening a separate form.

## When to use

- Editing a single short value such as a document title or project name without opening a separate modal.
- Detail views and card headers that are read far more often than edited.
- Fast keyboard editing with Enter to save and Escape to cancel.

## When not to use

- Multi-field forms that require coordinated validation and explicit submission.
- Surfaces where editability is invisible and users never discover they can click to edit.

## Accessibility

- Render the read-mode trigger as a real button whose aria-label includes the field name and current value.
- Move focus into the input when entering edit mode and restore focus to the trigger button after saving or canceling.
- Support Enter to commit and Escape to revert to the previous value.

## Alternatives

- [Text Field](text-field.md) — Always-open form inputs where immediate typing is expected.
- [Modal Dialog](modal-dialog.md) — Editing several related properties together.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/inline-edit)
