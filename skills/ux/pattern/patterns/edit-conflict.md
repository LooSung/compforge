# Edit Conflict Resolution · 동시 편집 충돌 해결

- Slug: `edit-conflict` · Kind: component · Category: `risky-actions` (Risky actions and undo)
- Summary: Merging when someone else saved first, asking only about fields both changed.
- Summary (ko): 다른 사람이 먼저 저장했을 때 겹친 칸만 골라 합치기

Edit conflict resolution merges changes when someone else saved the same item while this person was editing, without discarding their input. Fields only one side changed merge on their own; only fields both changed differently show the two values side by side to choose from.

## When to use

- Several people edit the same product, document or setting through a form.
- Changes merge when saving, without live co-editing.
- Overwriting would silently lose someone else's edit.

## When not to use

- Only one person ever edits the item.
- The editor supports live character-level co-editing with shared cursors.
- Conflicts are rare and the last save may simply win.

## Accessibility

- Put the conflict notice next to the save button and say in words who saved first.
- Offer each conflicting field as two radios, mine and theirs, grouped in a fieldset with a legend.
- Keep the save button disabled until every field is chosen.
- Announce the save result with role="status".

## Alternatives

- [Version History](version-history.md) — Letting people restore an earlier version after saving.
- [Diff Viewer](diff-viewer.md) — Comparing changes line by line.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/edit-conflict)
