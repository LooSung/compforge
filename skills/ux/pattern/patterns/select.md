# Select · 셀렉트

- Slug: `select` · Kind: component · Category: `selection` (Selection controls)
- Summary: A dropdown for choosing one item from a list.
- Summary (ko): 목록에서 하나 고르는 드롭다운
- Compare: [Dropdown / Picker](../comparisons/dropdown-picker.md), [Select / Combobox](../comparisons/select-combobox.md), [Select / Dropdown Menu](../comparisons/select-dropdown-menu.md)

A select is a dropdown for choosing one item from a fixed list. Styling the native select element keeps the operating system's picker on phones and its keyboard and assistive technology support.

## When to use

- There are six or more options that would take a lot of room laid out.
- Lists people already know, such as regions, countries, or years.
- It must match the height of other inputs in a form.

## When not to use

- There are two to five options to compare (use a radio group).
- The list is so long people need to search it (use a combobox).
- People choose several (use a multi-select).

## Accessibility

- It's a native select, so keyboard use, first-letter jumping, and screen reader support come from the browser.
- Before a choice, show an unselectable placeholder option.
- The hint connects with aria-describedby.
- The arrow icon is decorative, so it's aria-hidden and doesn't block clicks.

## Alternatives

- [Radio Group](radio-group.md) — Few enough options to lay out.
- [Combobox](combobox.md) — Long enough that people need to type to find one.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/select)
