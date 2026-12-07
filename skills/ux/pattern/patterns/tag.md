# Tag · 태그

- Slug: `tag` · Kind: component · Category: `indicator` (Indicators)
- Summary: A small label for a category.
- Summary (ko): 분류를 나타내는 작은 라벨
- Compare: [Chip / Tag](../comparisons/chip-tag.md)

A tag attaches the category or topic of a post or item as a small label. In edit views, each tag can have a remove button.

## When to use

- You show the category or topic of a post, task, or file.
- Several categories apply at once.
- People need to remove them one by one while editing.

## When not to use

- Pressing should filter (use filter chips).
- You're showing a state (use a status dot).
- People create tags by typing (use a tag input).

## Accessibility

- Put the tag name in the remove button's name ("Remove accessibility tag") to tell the buttons apart.
- Color only helps sort; the words carry the meaning.
- Keep the background and text contrast at 4.5:1 or more.
- The × symbol is decorative, so it's aria-hidden.

## Alternatives

- [Filter Chip](filter-chip.md) — Conditions pressed on and off.
- [Tag Input](tag-input.md) — Creating tags while typing.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/tag)
