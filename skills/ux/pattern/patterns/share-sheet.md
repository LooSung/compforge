# Share Sheet · 공유 시트

- Slug: `share-sheet` · Kind: component · Category: `reaction-share` (Reactions and sharing)
- Summary: Opening the device's share window.
- Summary (ko): 기기의 공유 창 열기
- Compare: [Share / Copy Link](../comparisons/share-copy-link.md), [Share / Export](../comparisons/share-export.md)

A share sheet opens the device's share window (navigator.share) when the share button is pressed, and a small sheet with copy link, message, and email in browsers without it. The icon follows the platform: a box and arrow on iOS, three dots on Android.

## When to use

- Content worth sending to others, such as posts, products, or places.
- Many users are on mobile.
- You want to leave the choice of apps to the device.

## When not to use

- Sending to specific people (use send/forward).
- Copying the address is enough (use copy link).
- Screens with no address to share.

## Accessibility

- The share button uses text together with its icon.
- The fallback sheet is role=dialog and closes with Esc.
- On open, focus goes to the first target.
- If people cancel the device share, don't open the fallback sheet.

## Alternatives

- [Copy Link](copy-link.md) — Copying just the address.
- [QR Sharing](qr-sharing.md) — Passing it by camera to someone nearby.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/share-sheet)
