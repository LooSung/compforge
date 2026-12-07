# Limited Access · 일부만 허용

- Slug: `limited-access` · Kind: component · Category: `onboarding` (First run)
- Summary: Using only the allowed scope and changing it when needed.
- Summary (ko): 허용받은 범위만 쓰고 필요할 때 범위 바꾸기

When people allow only part of something, such as a few photos, limited access draws the screen from that scope and says so in one line. If more is needed, they can change the selection right there.

## When to use

- Permissions that can be granted in part, such as photos or contacts.
- The feature works with only part.
- The system screen for changing the scope can be opened.

## When not to use

- You'd keep pestering for full access.
- You'd block the feature because only part was allowed.
- You'd hide the way to change the scope.

## Accessibility

- Say how many photos are viewable in one role=status line.
- Each photo button is named for its position.
- The checkboxes in the selection screen are grouped with fieldset and legend.
- Selected photos show two cues: a border and a check mark.

## Alternatives

- [System Permission Dialog](system-permission-dialog.md) — Getting the permission for the first time.
- [File Upload](file-upload.md) — Letting people choose files without the permission.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/limited-access)
