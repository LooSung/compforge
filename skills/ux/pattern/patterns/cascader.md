# Cascader · 단계별 지역 선택

- Slug: `cascader` · Kind: component · Category: `selection` (Selection controls)
- Summary: Picking a parent opens its children, such as region then district.
- Summary (ko): 시·도 → 구·군처럼 상위를 골라야 하위가 열림

A cascader opens the options under each pick in the next column. Picking the last level closes the panel and shows the chosen path on one line.

## When to use

- The upper level decides the lower one, such as region then district.
- Each level has about ten options that fit in one column.
- People already know the hierarchy (regions, product categories).

## When not to use

- Four or more levels deep (a tree or search works better).
- Many people could just type the name (search with a combobox).
- Narrow phone screens (a list that moves screen by screen works better).

## Accessibility

- Name each column, such as "Region" and "District", so people know which level they are on.
- Up and down arrows move within a column; left and right move between columns.
- Closing with Esc returns focus to the button that opened it.

## Alternatives

- [Combobox](combobox.md) — Typing a name to find it directly.
- [Select](select.md) — Picking from one list with no levels.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/cascader)
