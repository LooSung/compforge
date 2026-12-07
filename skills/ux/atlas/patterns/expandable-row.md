# Expandable Row · 행 펼치기

- Slug: `expandable-row` · Kind: component · Category: `list-table` (Lists and tables)
- Summary: Open a table row to show its details below it.
- Summary (ko): 표의 한 행을 펼쳐 세부 내용을 아래에 표시

An expandable row puts a toggle before each row and opens that row's details right below it. The table keeps its columns, and only the rows people need get the extra detail.

## When to use

- Each row has details that do not fit in columns, such as an order history.
- Scanning a table and looking closely at only a few rows.
- Showing details without moving to another screen.

## When not to use

- Details of every row must be compared together (spread them into columns).
- The details are long or have a lot to do (use a detail page or a drawer).
- There are few rows, so showing everything up front is fine.

## Accessibility

- The toggle has aria-expanded and aria-controls for its state and the row it opens.
- Put which row it is in the button name ("Order of December 1, details").
- Hide the detail row with hidden so it stays out of the reading order while closed.

## Alternatives

- [Data Table](data-table.md) — Columns alone are enough, with no details.
- [Accordion](accordion.md) — Expanding a list rather than a table.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/expandable-row)
