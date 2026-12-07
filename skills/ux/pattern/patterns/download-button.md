# Download Button · 다운로드 버튼

- Slug: `download-button` · Kind: component · Category: `button` (Buttons and states)
- Summary: Taking a file to the device.
- Summary (ko): 기기에 파일을 내려받기
- Compare: [Save / Download](../comparisons/save-download.md)

A download button takes a file to the device and writes the format and size on it. People know what they get before pressing, and it is told apart from saving inside the app.

## When to use

- Files people need to keep, like receipts and manuals.
- Opening or printing outside the app.
- The size matters before using data.

## When not to use

- Seeing it again inside the app is enough (use a wishlist or bookmark).
- Making a new file in a chosen format (use export).
- It can be read on a new screen.

## Accessibility

- It is a link with the download attribute, so keyboard and new-tab behavior stay.
- The link text has the file name, format and size (WCAG 2.4.4).
- role="status" says it has started after pressing (WCAG 4.1.3).

## Alternatives

- [Export](export.md) — Making a file in a chosen format.
- [Wishlist / Bookmark](wishlist-bookmark.md) — Keeping it inside the app.
- [Copy Button](copy-button.md) — Moving a short text.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/download-button)
