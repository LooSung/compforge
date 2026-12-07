# Send / Forward · 보내기와 전달

- Slug: `send-forward` · Kind: component · Category: `reaction-share` (Reactions and sharing)
- Summary: Passing an existing item to someone else.
- Summary (ko): 기존 항목을 다른 사람에게 전달

Send/forward is a picker for sending a photo or message to other people in the app. People search by name, check several, add a note, and send with a button that says how many will receive it.

## When to use

- Passing an item along inside a messenger or collaboration tool.
- Sending to several people at once.
- The recipients are inside the app.

## When not to use

- Sending outside the app (use a share sheet).
- Posting again to your own feed (use a repost).
- Hundreds of recipients.

## Accessibility

- The recipient list is a fieldset of checkboxes.
- The search and message fields have names.
- When there's no one to send to, the button is disabled.
- The result is announced with role=status.

## Alternatives

- [Share Sheet](share-sheet.md) — Sending to apps on the device.
- [Repost](repost.md) — Posting again to your own feed.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/send-forward)
