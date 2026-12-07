# File Upload · 파일 업로드

- Slug: `file-upload` · Kind: component · Category: `special-input` (Special input)
- Summary: An area for dragging and dropping files.
- Summary (ko): 끌어다 놓는 업로드 영역

A file upload takes files dropped in or chosen with a button. It states the allowed types and sizes up front, rejects files that don't fit with the reason, and lets people remove uploaded files from the list.

## When to use

- You need files such as proof documents, a résumé, or photos.
- People upload several files at once.
- There are type and size limits.

## When not to use

- A single photo must be cropped or adjusted right away (use with an image cropper).
- Very large files (they need progress notices and resumable uploads).
- Taking a photo with the camera is the main use on phones (consider the capture attribute).

## Accessibility

- The drop area is a label wrapping a real file input, so keyboard and screen reader users use it like a button.
- While dragging, the border and background change to show where to drop.
- Rejected files are explained with role="status".
- Remove buttons in the list include the file name, such as "Remove receipt.jpg".

## Alternatives

- [Progress Toast](progress-toast.md) — Showing progress when uploading takes a while.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/file-upload)
