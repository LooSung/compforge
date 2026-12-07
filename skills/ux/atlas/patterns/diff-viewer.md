# Diff Viewer · 변경 비교 뷰

- Slug: `diff-viewer` · Kind: component · Category: `list-table` (Lists and tables)
- Summary: Comparing removed and added text or code line by line.
- Summary (ko): 이전 내용과 바뀐 내용을 삭제(-)·추가(+) 줄 단위로 대조해 보여 주는 뷰

Diff viewer displays deletions (-) and additions (+) side by side with clear symbols, tinted rows, and an option to hide unchanged context lines.

## When to use

- Comparing old and new text or code line by line during code reviews or policy updates.
- Inspecting exact additions and deletions before approving or merging a change.
- Filtering out unchanged context lines to focus on the modified lines.

## When not to use

- Comparing visual differences between two images (use a Before/After Slider instead).
- Read-only screens where only the final version matters.

## Accessibility

- Never rely on red and green backgrounds alone; include -/+ prefixes and screen-reader labels ("Removed:", "Added:").
- Set aria-pressed on the changed-only toggle button to expose the active filter.
- Maintain strong text contrast over tinted addition and deletion rows.

## Alternatives

- [Version History](version-history.md) — Browsing past snapshots and restoring an earlier version.
- [Data Table](data-table.md) — Comparing structured attributes rather than line edits.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/diff-viewer)
