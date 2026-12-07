# Type to Confirm · 입력해서 확인

- Slug: `type-to-confirm` · Kind: component · Category: `risky-actions` (Risky actions and undo)
- Summary: A delete button that turns on only after typing the name.
- Summary (ko): 지울 대상의 이름을 입력해야 켜지는 삭제 버튼

Type to confirm shows what goes away before an irreversible delete and turns the button on only after the exact name of the target is typed. It makes people read and think once more than a confirm button pressed out of habit.

## When to use

- Irreversible deletion.
- Deletion that affects other people too.
- Targets with similar names that could be confused.

## When not to use

- Reversible deletion such as moving to trash (use trash).
- Light actions done often.
- The name to type is too long or hard to remember.

## Accessibility

- role="alertdialog" ties the title and the list of what disappears as its name and description.
- The button stays disabled until the input matches.
- Autocomplete and spell check are turned off so the input isn't altered.

## Alternatives

- [Confirmation Dialog](confirmation-dialog.md) — One light confirmation is enough.
- [Hold to Confirm](hold-to-confirm.md) — Confirming by holding the button.
- [Account Deletion](account-deletion.md) — Deleting a whole account.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/type-to-confirm)
