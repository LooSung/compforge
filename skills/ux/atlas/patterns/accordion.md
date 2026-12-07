# Accordion · 아코디언

- Slug: `accordion` · Kind: component · Category: `disclosure` (Disclosure)
- Summary: A vertical list whose titles open and close their content.
- Summary (ko): 제목을 눌러 내용을 펼치고 접는 세로 목록
- Compare: [Accordion / Read More](../comparisons/accordion-read-more.md), [Tabs / Accordion](../comparisons/tabs-accordion.md)

An accordion shows only the titles of several sections at first, and people press the ones they want to open. It fits long information into a short screen.

## Origin

Named after the musical instrument whose bellows fold and unfold: sections fold and unfold to shrink and expand the content.

## When to use

- Content where people read only the items they need, such as an FAQ.
- You organize long settings or information into sections on mobile.
- The titles alone are enough to predict the content.

## When not to use

- Most people need to read everything.
- People need to compare the content of different sections.
- The content is only a line or two, so there's no reason to fold it.

## Accessibility

- Make each title a &lt;button> inside a heading to support both document structure and keyboard use.
- aria-expanded announces whether it's open, and aria-controls the panel it opens.
- Connect each panel to its title with role="region" and aria-labelledby.
- The arrow's rotation animation turns off with prefers-reduced-motion.

## Alternatives

- [Tabs](tabs.md) — Content at the same level, split sideways.
- [Drawer](drawer.md) — Details kept apart from the main content.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/accordion)
