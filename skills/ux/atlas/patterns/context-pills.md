# Context Pills · 컨텍스트 관리

- Slug: `context-pills` · Kind: component · Category: `ai` (AI screens)
- Summary: Inspecting and pruning the files and memories an AI references.
- Summary (ko): AI가 참고 중인 파일과 기억을 칩으로 보여 주고 필요 없는 항목을 제외하는 UI

Context pills surface the documents, rules, and saved memories currently attached to an AI prompt as removable chips so users can control what shapes the response.

## When to use

- Making visible which documents, open files, or saved memories an AI model is referencing.
- Letting users prune stale memories or sensitive files before submitting a prompt.
- Workspaces where users directly control what context shapes the AI answer.

## When not to use

- Dozens of referenced sources would crowd the prompt area (collapse into a summary badge and popover).
- Fixed system instructions that the user cannot inspect or remove.
- Tracking upload progress and file validation errors (use File Attachment instead).

## Accessibility

- Give each remove button a specific aria-label naming the item (for example, "Remove Previous conversation memory").
- Announce removals and restorations via role="status".
- Do not rely on color alone to distinguish files from memories; include clear naming or labels.

## Alternatives

- [File Attachment](file-attachment.md) — Uploading new files and displaying upload progress or errors.
- [Prompt Input](prompt-input.md) — Simple text entry without explicit context controls.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/context-pills)
