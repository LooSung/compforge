# Combobox · 콤보박스

- Slug: `combobox` · Kind: component · Category: `selection` (Selection controls)
- Summary: Autocomplete that narrows choices as you type.
- Summary (ko): 입력하며 좁혀 고르는 자동완성
- Compare: [Autocomplete / Search Suggestion](../comparisons/autocomplete-search-suggestion.md), [Select / Combobox](../comparisons/select-combobox.md)

A combobox keeps only the options that match what people type and lets them pick one. A long list can be searched with a few letters instead of scrolling.

## Origin

"Combo" means combination: it combines a box for typing (a text box) with a list for choosing (a list box).

## When to use

- Lists with many options, such as cities, companies, or people.
- People know part of the name they're looking for.
- People need to choose quickly with the keyboard.

## When not to use

- There are only a few options (use a select or a radio group).
- People must freely enter values not in the list (add suggestions to a text field).
- People choose several (use a multi-select or a tag input).

## Accessibility

- Follow the WAI-ARIA combobox pattern with role="combobox", aria-expanded, and aria-controls.
- Options moved through with ↑/↓ are announced with aria-activedescendant while focus stays in the input.
- Enter chooses, Esc closes the list, and pressing Esc again clears the input.
- Skip key handling during Korean input composition so characters aren't cut off.

## Alternatives

- [Select](select.md) — Short lists.
- [Search Field](search-field.md) — Filtering a list rather than choosing from it.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/combobox)
