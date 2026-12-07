# Grouped List · 그룹 목록

- Slug: `grouped-list` · Kind: component · Category: `list-table` (Lists and tables)
- Summary: A grouped list whose headers stick as you scroll.
- Summary (ko): 머리말이 따라붙는 묶음 목록

A grouped list splits a long list by initial letter or date and keeps the current group's header stuck at the top while scrolling, so people always know where they are.

## When to use

- Long lists that can be grouped by a criterion, such as contacts or records by date.
- People check their position while scrolling.
- Groups contain different numbers of items.

## When not to use

- There's only one group.
- Short lists.
- Groups need folding (use an accordion).

## Accessibility

- Each group is a section with a heading, so people can move by heading.
- Each group's list is named by its heading, so its size is read along with it.
- The scroll area is a named region that takes focus and scrolls with the keyboard.
- Sticky headers use only CSS position: sticky.

## Alternatives

- [List](list.md) — When no grouping is needed.
- [Accordion](accordion.md) — Folding and unfolding groups.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/grouped-list)
