# Tag Input · 태그 입력

- Slug: `tag-input` · Kind: component · Category: `text-input` (Text input)
- Summary: A field where typed words stack up as chips.
- Summary (ko): 입력하면 칩으로 쌓이는 필드

A tag input turns a word into a chip when people press Enter or a comma. Several keywords go into one field, and each chip can be removed on its own.

## When to use

- You take several values, such as interests, tech stack, or recipients.
- The options aren't fixed, so people must type them.
- People need to see the values they added and remove them one by one.

## When not to use

- The options are fixed (use checkboxes or a multi-select).
- There's only one value (use a text field).
- There are a great many values (use a list editing screen).

## Accessibility

- Each chip has a remove button whose name says what it removes, such as "Remove design".
- Announce additions and removals ("Added the development tag") with role="status".
- Ignore Enter during Korean input composition so the last character isn't cut off.
- Backspace in an empty field removes the last tag, and focus stays in the input afterward.

## Alternatives

- [Checkbox](checkbox.md) — Choosing several from fixed options.
- [Text Field](text-field.md) — A single value.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/tag-input)
