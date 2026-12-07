# Data Table · 데이터 테이블

- Slug: `data-table` · Kind: component · Category: `list-table` (Lists and tables)
- Summary: Comparing and sorting data by column.
- Summary (ko): 열 기준으로 데이터를 비교하고 정렬

A data table compares values in rows and columns and sorts them when a column header is pressed. Numbers align right with fixed-width digits, and the header stays in place on scroll.

## When to use

- You compare the same items by several measures, such as sales by branch.
- People need to sort to see rankings.
- Admin tools on wide screens.

## When not to use

- There are only one or two columns (use a list).
- Many columns on small screens (switch to a card list).
- Tables used for layout (use CSS grid).

## Accessibility

- Use a real table, caption, and th scope so each cell is read with its header.
- Sort buttons sit inside the headers, and the sorted column announces its direction with aria-sort.
- The first cell of each row is th scope="row", which becomes the row's name.
- Numbers use tabular-nums so the digits line up.

## Alternatives

- [List](list.md) — Few values, only scanned.
- [Selectable Table](selectable-table.md) — Choosing and acting on several rows.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/data-table)
