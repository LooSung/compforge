# Tooltip · 툴팁

- Slug: `tooltip` · Kind: component · Category: `overlay` (Overlays)
- Summary: A short hint shown on hover or keyboard focus.
- Summary (ko): 마우스를 올리거나 포커스하면 나타나는 짧은 설명
- Compare: [Tooltip / Popover](../comparisons/tooltip-popover.md)

A tooltip shows a short supporting explanation when people hover over or focus an icon or term. Its content must be plain text that can't be clicked.

## Origin

A short tip attached to a tool, the icons of a toolbar. It began as the name that appeared when hovering toolbar buttons whose pictures alone didn't explain them.

## When to use

- You briefly explain what an icon button means.
- You explain a technical term or how something is calculated in one sentence.
- The information is nice to know but not needed to finish the task.

## When not to use

- The information is essential to the task (show it all the time).
- You need interactive elements such as links or buttons.
- Touch is the main way people use it.

## Accessibility

- Give the tooltip role="tooltip" and connect it to the trigger with aria-describedby.
- It appears at once on keyboard focus and after a short delay on hover.
- Esc closes it, and it doesn't disappear when the pointer moves onto it (WCAG 1.4.13).
- Give icon-only triggers their own aria-label. A tooltip is a description, not a name.

## Alternatives

- [Popover](popover.md) — An explanation with links or buttons.
- [Inline Validation](inline-validation.md) — A hint that's always visible under a field.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/tooltip)
