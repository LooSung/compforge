# Search Suggestions · 검색어 추천

- Slug: `search-suggestions` · Kind: component · Category: `search-discovery` (Search and discovery)
- Summary: Suggesting completions for the query being typed.
- Summary (ko): 입력 중인 검색어를 완성해 제안
- Compare: [Autocomplete / Search Suggestion](../comparisons/autocomplete-search-suggestion.md)

Search suggestions list possible completions while people type in the search box. The typed part stays as is and only the added part is bold, and nothing is preselected, so Enter always searches exactly what was typed.

## When to use

- Services where queries are fairly predictable, such as products or places.
- Names whose spelling or spacing is confusing.
- You want people to type less of a long query.

## When not to use

- People must choose only from a fixed list (use a combobox).
- There isn't enough data to suggest from.
- The input is sensitive and suggestions shouldn't show.

## Accessibility

- The input is role="combobox" and the suggestion list a listbox.
- Moving through suggestions with ↑/↓ is announced with aria-activedescendant while focus stays in the input.
- Esc closes the list, and keystrokes aren't intercepted during Korean input composition.
- The form has role="search" so it can be found as a search region.

## Alternatives

- [Combobox](combobox.md) — Choosing only values in a list.
- [Search Field](search-field.md) — Searching right away without suggestions.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/search-suggestions)
