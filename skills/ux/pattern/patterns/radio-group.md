# Radio Group · 라디오 그룹

- Slug: `radio-group` · Kind: component · Category: `selection` (Selection controls)
- Summary: Choosing one of several.
- Summary (ko): 여러 개 중 하나 고르기
- Compare: [Radio Group / Checkbox](../comparisons/radio-group-checkbox.md)

A radio group lays out all the options and lets people choose exactly one. Because the options can be compared at a glance, it works well for choices that differ in price or terms.

## Origin

From the preset buttons on old car radios: pressing one popped out the one already pressed, so only one was ever down. That behavior became the name.

## When to use

- There are two to five options that need comparing.
- Each option needs a note, such as a price or period.
- One option must be chosen (a default can be preselected).

## When not to use

- There are many options (use a select or a combobox).
- A single setting that turns on and off (use a switch).
- People can choose several (use checkboxes).

## Accessibility

- Group it with fieldset and legend so the question is read along with the options.
- Native radio inputs let the arrow keys move between options while Tab passes the group in one step.
- The whole card is the label, so the pressable area is large.
- The selected state shows with a filled radio mark, not only a border color.

## Alternatives

- [Select](select.md) — Many options or little space.
- [Segmented Control](segmented-control.md) — Two to four short options that change the view.
- [Checkbox](checkbox.md) — Choosing several.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/radio-group)
