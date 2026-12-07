# Emoji Picker · 이모지 선택기

- Slug: `emoji-picker` · Kind: component · Category: `text-input` (Text input)
- Summary: A panel for picking emoji by category or search.
- Summary (ko): 분류와 검색으로 이모지를 고르는 판

An emoji picker opens a panel from a button beside the input, where people find emoji by category or by name and add them to the text. Picking one closes the panel and returns to the input.

## When to use

- Adding feeling to short text such as comments or chat.
- Desktop screens where the system emoji keyboard is hard to open.
- Showing the emoji your service uses most first.

## When not to use

- Picking one of a few reactions (use emoji reactions).
- Giving a score (use an emoji rating).
- Formal documents or form fields.

## Accessibility

- Name each emoji button, such as "sun", so the raw character is not read out.
- Search finds emoji by name, so people can pick one without knowing its category.
- Picking one closes the panel and returns focus to the input to keep writing.

## Alternatives

- [Emoji Reaction](emoji-reaction.md) — Adding only set reactions to a post.
- [Slash Command Menu](slash-command-menu.md) — Inserting it by typing while you write.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/emoji-picker)
