# Segmented Control · 세그먼트 컨트롤

- Slug: `segmented-control` · Kind: component · Category: `selection` (Selection controls)
- Summary: Joined buttons for choosing one of two to five options.
- Summary (ko): 2~5개의 선택지 중 하나를 고르는 붙어 있는 버튼 묶음
- Compare: [Tabs / Segmented Control](../comparisons/tabs-segmented-control.md)

A segmented control lines up a few mutually exclusive options as joined buttons and lets people pick one. It's often used to view the same data by a different measure or layout.

## When to use

- You change the measure of the same data, such as daily, weekly, or monthly.
- You switch the display, such as list view or card view.
- There are two to five options with short labels.

## When not to use

- There are many options or long labels (consider a dropdown).
- It moves to an entirely different content area.
- People need to choose several at once.

## Accessibility

- Use native radio inputs so the browser handles arrow-key movement and selection.
- Name the group with &lt;fieldset> and &lt;legend> (it can be visually hidden).
- The selected state changes background, shadow, and weight together, not color alone.
- Draw the focus ring on the visible label with peer-focus-visible instead of on the hidden input.

## Alternatives

- [Tabs](tabs.md) — Switching between different content panels.
- [Switch](switch.md) — Two states, on and off.
- [Select](select.md) — Six or more options.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/segmented-control)
