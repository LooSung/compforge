# Repeatable Fields · 반복 입력 그룹

- Slug: `repeatable-fields` · Kind: component · Category: `text-input` (Text input)
- Summary: Adding and removing a group of fields entered together, one row at a time.
- Summary (ko): 함께 입력하는 필드 묶음을 한 행씩 추가하고 지우기

Repeatable fields group the inputs that belong together, such as an item and its quantity, into one row that people add or remove as often as needed. Adding a row moves focus to its first field; removing one moves focus to the row that takes its place.

## When to use

- The number of identically structured entries is not known in advance, such as quote line items, guests or past jobs.
- The values in a row belong together and must be entered and removed together.
- A count or total should update as soon as rows are added or removed.

## When not to use

- Each entry is a single value (a tag input is shorter and faster).
- Each row needs too many inputs to fit on one line (consider a multi-step form or a separate edit screen per row).
- There are hundreds of rows or people need sorting and search (edit in a data table).

## Accessibility

- Wrap each row in a fieldset with a legend ("Item 2") and label every input as well as the visible column headings, so people hear which row and value they are in.
- Include the row in each remove button's name ("Remove item 2") so the page never has several identically named buttons.
- Move focus to the new row's first field after adding, and to the row that takes its place after removing, so focus is never left on a removed element.
- Disable the add and remove buttons at the maximum and minimum row counts, and announce count or total changes with role="status".

## Alternatives

- [Tag Input](tag-input.md) — Collecting a list of short single values.
- [Multi-step Form](multi-step-form.md) — One entry needs so many inputs that they should be split into steps.
- [Data Table](data-table.md) — Managing many rows that people sort and scan.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/repeatable-fields)
