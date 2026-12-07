# Filter Chip · 필터 칩

- Slug: `filter-chip` · Kind: component · Category: `selection` (Selection controls)
- Summary: Filters you press to turn on and off.
- Summary (ko): 눌러서 켜고 끄는 필터
- Compare: [Chip / Badge](../comparisons/chip-badge.md), [Chip / Tag](../comparisons/chip-tag.md)

Filter chips line up short conditions above a list and turn them on and off when pressed. Results update right away, so people can add and remove conditions one at a time until they find what they want.

## When to use

- People stack several short conditions, such as Wi-Fi or parking.
- Above a list whose results update right away.
- You quickly show a few frequently used conditions.

## When not to use

- There are many conditions or ranges to set (use a filter panel).
- Only one can be chosen (use a segmented control).
- Form input values (use checkboxes).

## Accessibility

- Chips are toggle buttons with aria-pressed, so their on state is read out.
- Chips that are on show a check mark as well as color.
- Group the chips with role="group" and a name that says what they filter.
- Announce the result count with aria-live.

## Alternatives

- [Segmented Control](segmented-control.md) — Switching views where only one is chosen.
- [Checkbox](checkbox.md) — Choosing several within a form.
- [No Filter Results](no-filter-results.md) — When stacked conditions leave no results.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/filter-chip)
