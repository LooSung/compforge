# Tabs · 탭

- Slug: `tabs` · Kind: component · Category: `disclosure` (Disclosure)
- Summary: A menu that switches between related content on the same screen.
- Summary (ko): 같은 화면 안에서 관련 콘텐츠를 나눠 전환하는 메뉴
- Compare: [Tabs / Accordion](../comparisons/tabs-accordion.md), [Tabs / Segmented Control](../comparisons/tabs-segmented-control.md)

Tabs split related content into panels and show one panel at a time, so people can switch quickly between information at the same level without leaving the page.

## When to use

- You split different aspects of the same thing, such as details, reviews, and shipping.
- People only need to see one group of information at a time.
- There are about two to six tabs with short labels.

## When not to use

- People need to compare the contents of several panels at once.
- The steps must be done in order.
- There are so many tabs that the sideways scroll gets long.

## Accessibility

- Connect the parts with role="tablist", "tab", and "tabpanel" plus aria-selected and aria-controls.
- With a roving tabIndex, one Tab enters the tab list and the left and right arrows move between tabs.
- Home and End move to the first and last tab.
- Give the panel tabIndex=0 so keyboard users can reach its content directly.

## Alternatives

- [Segmented Control](segmented-control.md) — Switching how the same data is shown.
- [Accordion](accordion.md) — Several sections stacked vertically on mobile.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/tabs)
