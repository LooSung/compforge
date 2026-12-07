# Color Picker · 색상 선택

- Slug: `color-picker` · Kind: component · Category: `special-input` (Special input)
- Summary: Choosing a color from a palette or a spectrum.
- Summary (ko): 팔레트나 스펙트럼에서 색 고르기

A color picker offers a few preset colors as round swatches, and the browser's color chooser for any other color. The chosen color shows in a preview and as a color code.

## When to use

- People choose colors to tell things apart, such as tags, calendars, or labels.
- The usable colors are fixed, as with brand colors.
- The result can be previewed right away.

## When not to use

- Color is the only way meaning is conveyed (add a name or icon too).
- Precise color adjustment, as in design tools (use a dedicated picker).
- There are only two or three options and names matter more (use a radio group).

## Accessibility

- Swatches are native radios with names (blue, green), chosen with the arrow keys.
- The chosen swatch shows a thick border as well as its color.
- The chosen color code is shown as text, so it can be checked without seeing the color.
- Custom picking uses the browser's input type=color as is.

## Alternatives

- [Radio Group](radio-group.md) — When choosing by name is clearer.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/color-picker)
