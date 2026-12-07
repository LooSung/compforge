# Search Field · 검색창

- Slug: `search-field` · Kind: component · Category: `text-input` (Text input)
- Summary: A search input with a clear button and a shortcut.
- Summary (ko): 지우기 버튼과 단축키가 있는 검색 입력
- Compare: [Search / Zoom In](../comparisons/search-zoom-in.md)

A search field adds a clear button and a jump-to shortcut (/) to the search input. The list narrows as people type, and the query can be cleared and retyped in one step.

## When to use

- Long lists people need to search, such as documents, settings, or menus.
- Tool-like screens where search is used often.
- Results can narrow as people type.

## When not to use

- A separate results page is needed, as with site-wide search (move there by submitting a form).
- There are only a few options (use filters or a segmented control).
- The page already uses the / shortcut for something else.

## Accessibility

- Put it inside a role="search" region so people can jump to it as a landmark.
- Announce the shortcut with aria-keyshortcuts, and don't react while people are typing in another field.
- The clear button has a name ("Clear search") and returns focus to the input after it's pressed.
- Esc also clears the query, and the results list announces changes with aria-live.

## Alternatives

- [Command Palette](command-palette.md) — Finding commands and pages in one place.
- [No Results](no-results.md) — The screen to show when nothing matches.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/search-field)
