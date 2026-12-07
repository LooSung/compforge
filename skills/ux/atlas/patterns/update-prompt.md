# Update Prompt · 업데이트 안내

- Slug: `update-prompt` · Kind: component · Category: `leave-return` (Leaving and returning)
- Summary: Telling updates that can wait apart from ones that can't.
- Summary (ko): 미룰 수 있는 업데이트와 꼭 해야 하는 업데이트를 나눠 알리기

An update prompt briefly shows what's new in a version. An optional update offers Later; a required update replaces the close button with why it's needed, so people know what's blocking them.

## When to use

- You recommend an update while announcing new features.
- Older versions must be blocked for security reasons.
- The server changed and older versions no longer work.

## When not to use

- You'd show it for every minor fix.
- You'd remove the close option when it isn't required.
- You'd block the app for no reason.

## Accessibility

- Required updates use role="alertdialog" and optional ones role="dialog".
- The title is connected as the window's name.
- When required, the reason is written out instead of a close option.

## Alternatives

- [Alert Banner](alert-banner.md) — Announcing without blocking the screen.
- [Alert Dialog](alert-dialog.md) — An ordinary warning window.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/update-prompt)
