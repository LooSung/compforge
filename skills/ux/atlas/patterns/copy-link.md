# Copy Link · 링크 복사

- Slug: `copy-link` · Kind: component · Category: `reaction-share` (Reactions and sharing)
- Summary: Copying an address and confirming it.
- Summary (ko): 주소를 복사하고 알려 주기
- Compare: [Share / Copy Link](../comparisons/share-copy-link.md)

Copy link places a read-only address field beside a copy button. Copying also selects the address, so people can copy it by hand if the clipboard is blocked, and the result is announced for two seconds.

## When to use

- Showing an address and letting people copy it, such as an invite link or share URL.
- People should check the address before copying.
- A fallback for the share sheet.

## When not to use

- Values that aren't addresses, such as codes or numbers (use a copy button).
- There's no room to show the address.
- Opening it directly is enough, with no need to copy.

## Accessibility

- The address field is a read-only input connected to a label.
- On focus, the whole address is selected.
- The result is announced with role=status, and if it fails, people are guided to copy by hand.
- The button says Copy in words.

## Alternatives

- [Copy Button](copy-button.md) — Copying a code or number.
- [Share Sheet](share-sheet.md) — Sending to apps on the device.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/copy-link)
