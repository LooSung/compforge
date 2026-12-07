# Toggle Button · 토글 버튼

- Slug: `toggle-button` · Kind: component · Category: `button` (Buttons and states)
- Summary: Keeps its on or off state after it's pressed.
- Summary (ko): 선택 여부를 누른 뒤에도 유지
- Compare: [Switch / Toggle Button](../comparisons/switch-toggle-button.md)

A toggle button turns on when pressed and off when pressed again. It's used in formatting tools such as bold and italic, where several can be on together, and its on state stays visible.

## When to use

- Tool buttons that turn on and off, such as text formatting or view options.
- Several can be on at once.
- State is shown with icons inside a toolbar.

## When not to use

- An on/off that saves a setting (use a switch).
- Only one of several can be chosen (use a segmented control).
- An action that runs immediately (use a button).

## Accessibility

- Announce the pressed state with aria-pressed, and don't change the name ("Bold") with the state.
- Group related buttons with role="toolbar" and a name.
- The pressed state is clearly visible through background contrast.
- Even single-letter buttons convey their meaning with aria-label.

## Alternatives

- [Switch](switch.md) — Turning settings on and off.
- [Segmented Control](segmented-control.md) — Choosing only one.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/toggle-button)
