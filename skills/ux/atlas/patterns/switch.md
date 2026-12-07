# Switch · 스위치

- Slug: `switch` · Kind: component · Category: `selection` (Selection controls)
- Summary: A setting that turns on or off as soon as it's pressed.
- Summary (ko): 누르는 즉시 켜지고 꺼지는 설정 버튼
- Compare: [Switch / Checkbox](../comparisons/switch-checkbox.md), [Switch / Toggle Button](../comparisons/switch-toggle-button.md)

A switch shows two states, on and off, and applies the change the moment it's pressed. Like a light switch, there's no save button.

## When to use

- Settings that apply at once, such as notifications or dark mode.
- There are only two states: on and off.
- People change several items independently in a settings list.

## When not to use

- A choice inside a form that applies only after submitting (use a checkbox).
- There are three or more options.
- Consent must be explicitly marked as agreed, as with terms (use a checkbox).

## Accessibility

- Give a native &lt;button> role="switch" and aria-checked to announce its state.
- Connect the text label with &lt;label htmlFor> so pressing the label also toggles it.
- Connect a supporting description with aria-describedby.
- Show the on state with the knob position as well as color.

## Alternatives

- [Checkbox](checkbox.md) — A choice applied along with a form submission.
- [Segmented Control](segmented-control.md) — Two or more named states.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/switch)
