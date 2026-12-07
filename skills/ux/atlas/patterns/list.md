# List · 리스트

- Slug: `list` · Kind: component · Category: `list-table` (Lists and tables)
- Summary: Rows with an icon, a title, and extra details.
- Summary (ko): 아이콘, 제목, 부가 정보가 있는 행

A list gathers an icon, a title, a second line, and a value on the right into one row so people can scan many items. The whole row is one button, so pressing anywhere opens it.

## When to use

- You list items of the same shape, such as files, contacts, or settings.
- Each item has a short piece of extra information.
- Lists that open details when pressed.

## When not to use

- Several values are compared by column (use a data table).
- Images are the focus (use cards or a gallery).
- Each item has several controls (put separate buttons in the row).

## Accessibility

- It's a ul list, so the number of items is read along with it.
- The whole row is one button, and its name is read starting with the title.
- Icons and arrows are decorative, so they're aria-hidden.
- Long titles are truncated, but the full text stays in the DOM.

## Alternatives

- [Data Table](data-table.md) — Comparing by column.
- [Grouped List](grouped-list.md) — When group headers are needed.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/list)
