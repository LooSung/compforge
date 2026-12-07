# Column Mapping · CSV 열 매핑

- Slug: `column-mapping` · Kind: component · Category: `list-table` (Lists and tables)
- Summary: Connecting an uploaded file's columns to your fields, checked against the first row.
- Summary (ko): 업로드한 파일의 열을 서비스 필드에 연결하고 첫 행으로 확인

Column mapping lets people connect each column of an imported CSV or spreadsheet to the field the service expects. Column names can differ; a person picks the pairs and checks them against the first row's real values before importing.

## When to use

- Imported CSV or spreadsheet files name or order their columns differently, so they cannot be matched automatically.
- A person needs to confirm that differently named columns, such as "Contact" and "Mobile number", mean the same thing.
- You want to show the first row's real values before importing so people can check the match.

## When not to use

- Every file follows the same template with fixed column positions (a downloadable template and validation are enough).
- There are dozens of target fields, too many to pair on one screen (consider a step-by-step import wizard).
- The data is already in the service and the goal is sorting or comparing, not connecting.

## Accessibility

- Tie each target field name to its column picker with a &lt;label>, so it reads as "Mobile number, choose a column".
- Keep columns already used by another field in the list as disabled options instead of removing them, so people can tell why they are unavailable.
- Announce progress (1 of 2 connected) with role="status" so every change is read out.
- Build the preview as a description list (&lt;dl>) so each field name is read with its value.

## Alternatives

- [File Upload](file-upload.md) — Picking the file and reporting format errors before any columns are mapped.
- [Data Table](data-table.md) — Reviewing and sorting every imported row by column afterwards.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/column-mapping)
