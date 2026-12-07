# Divider · 구분선

- Slug: `divider` · Kind: component · Category: `indicator` (Indicators)
- Summary: A line between groups of content.
- Summary (ko): 내용 묶음 사이를 가르는 선

A divider draws a thin line between groups of content that differ, so people see where one group ends. It goes between groups, not between every row.

## When to use

- Separating menu groups that do different things.
- A narrow screen where spacing alone does not separate the groups.
- Splitting two ways of doing something with a word, such as "or".

## When not to use

- Between every row (so many lines hide the groups).
- Cards or background colours already separate the groups.
- Decoration only (more spacing works better).

## Accessibility

- A horizontal divider is an hr, so screen readers announce the break.
- A divider with "or" gets role="separator" with that word as its name.
- Many decorative lines make reading noisy, so keep them between groups.

## Alternatives

- [Grouped List](grouped-list.md) — Giving each group a heading.
- [List](list.md) — Separating rows with spacing only.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/divider)
