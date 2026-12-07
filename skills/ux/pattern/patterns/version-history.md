# Version History · 버전 기록

- Slug: `version-history` · Kind: component · Category: `risky-actions` (Risky actions and undo)
- Summary: Previewing an old version and restoring it as a new one.
- Summary (ko): 예전 버전을 미리 보고 새 버전으로 되돌리기

Version history lists saved versions, newest first, with who changed what. Choosing an older version previews it, and restoring stacks that content on top as a new version, so the current content stays in the record too.

## When to use

- Documents edited by several people.
- Content deleted by mistake must be recovered.
- People need to know who changed what and when.

## When not to use

- Undoing only the last action is enough (use undo).
- Restoring would delete the later versions.
- You wouldn't say what changed in each version.

## Accessibility

- The version list is radio buttons grouped with fieldset and legend.
- The current version is marked with a badge in text.
- The restore result is read with role="status".

## Alternatives

- [Undo](undo.md) — Undoing only the last action.
- [Timeline](timeline.md) — Showing records in time order.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/version-history)
