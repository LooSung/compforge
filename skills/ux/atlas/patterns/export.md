# Export · 내보내기

- Slug: `export` · Kind: component · Category: `reaction-share` (Reactions and sharing)
- Summary: Turning content into a file of a chosen format.
- Summary (ko): 내용을 골라 둔 형식의 파일로 만들기
- Compare: [Share / Export](../comparisons/share-export.md)

Export takes what is on the screen out as a file, like CSV or PDF. It shows what will be included and in which format, then says the name of the file.

## When to use

- Data for another program, like an order history.
- The format depends on the use.
- Keeping a record or handing it in.

## When not to use

- A link or message is enough (use a share sheet).
- Taking a file that already exists (use a download button).
- Asking for a choice when there is only one format.

## Accessibility

- The format choices are grouped with fieldset and legend.
- The result is announced with role="status" (WCAG 4.1.3).
- The button says in words what it does.

## Alternatives

- [Share Sheet](share-sheet.md) — Sending it to a person or app.
- [Download Button](download-button.md) — Taking an existing file as it is.
- [Progress Toast](progress-toast.md) — Making the file takes long.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/export)
