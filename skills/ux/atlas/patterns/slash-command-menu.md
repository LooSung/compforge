# Slash Command Menu · 슬래시 명령 메뉴

- Slug: `slash-command-menu` · Kind: component · Category: `text-input` (Text input)
- Summary: Typing / in the text to pick a block, replacing what was typed with it.
- Summary (ko): 본문에서 /를 입력해 블록을 고르고, 입력한 글자는 명령으로 바꾸기

A slash command menu opens a list of blocks when / is typed in a document. Typing more narrows the list and Enter turns the typed text, such as /table, into that block; Escape closes the list and leaves the text as typed.

## When to use

- People insert blocks in a document or note editor without leaving the keyboard.
- There are too many block types to fit on a toolbar.
- Frequent users find a block by typing a few letters of its name.

## When not to use

- The field often contains / as text, such as paths or dates.
- First-time users need to discover the features (pair it with a toolbar).
- Searching commands across the whole app (use a command palette).

## Accessibility

- Make the input role="combobox" linked to the list with aria-expanded, aria-controls and aria-activedescendant.
- Move the highlight with ↑/↓ and run it with Enter while focus stays in the input.
- Escape closes the list only and keeps what was typed.
- Announce the number of matches, or that nothing matches, through aria-live.

## Alternatives

- [Command Palette](command-palette.md) — Finding commands across the app with a shortcut.
- [Floating Formatting Toolbar](formatting-toolbar.md) — Letting first-time users see and pick features.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/slash-command-menu)
