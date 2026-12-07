# File Attachment · 파일 첨부

- Slug: `file-attachment` · Kind: component · Category: `ai` (AI screens)
- Summary: Attaching material to send, checking it, or removing it.
- Summary (ko): 보낼 자료를 첨부하고 확인하거나 빼기

File attachments show files to send with a question as chips above the input. Each shows its name, size, and upload progress, can be removed before sending, and explains right on the chip why a file can't be sent.

## When to use

- AI that reads documents or photos and answers.
- Sending several files at once.
- There are size or type limits.

## When not to use

- Screens whose main job is file management (use a file upload).
- Conversations that don't need attachments.
- Telling people about limits only after sending.

## Accessibility

- The chip list is named Attachments.
- Remove button names include the file name.
- Progress and errors are shown in text, and the bar is decorative.
- While uploading or when there's an error, send is disabled and the reason is given.

## Alternatives

- [File Upload](file-upload.md) — A drag-and-drop upload area.
- [Prompt Input](prompt-input.md) — An input with an attach button.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/file-attachment)
