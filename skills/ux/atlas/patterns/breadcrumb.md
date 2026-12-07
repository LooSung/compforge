# Breadcrumb · 브레드크럼

- Slug: `breadcrumb` · Kind: component · Category: `navigation` (Navigation)
- Summary: A row of links showing where the page sits in the site.
- Summary (ko): 지금 페이지가 어느 경로 아래에 있는지 보여주는 링크 묶음
- Compare: [Breadcrumb / Hierarchy Back](../comparisons/breadcrumb-hierarchy-back.md)

A breadcrumb shows the parent path to the current page on one line, so people can tell where they are and jump up a level in one step.

## Origin

From the fairy tale Hansel and Gretel, where the siblings drop breadcrumbs so they won't get lost. It means you can retrace the path you came by.

## When to use

- The hierarchy has three or more levels, such as categories or folders.
- People often land on deep pages straight from search or outside links.
- People often need to go back up to a parent list.

## When not to use

- The site is simple, with only one or two levels.
- You're showing progress through steps, such as checkout.
- You'd use it in place of browser history (Back).

## Accessibility

- Make a landmark with &lt;nav aria-label> and express the path as an ordered &lt;ol>.
- Keep the current page as text, not a link, and mark it with aria-current="page".
- The separator (›) is decorative, so hide it with aria-hidden.

## Alternatives

- [Hierarchy Back](hierarchy-back.md) — Stepping up one parent level instead of showing the full ancestor path.
- [Tabs](tabs.md) — Moving between screens at the same level.
- [Stepper / Step Indicator](stepper.md) — Showing ordered progress steps.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/breadcrumb)
