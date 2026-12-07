# QR Sharing · QR 공유

- Slug: `qr-sharing` · Kind: component · Category: `reaction-share` (Reactions and sharing)
- Summary: Passing a link through a code read by a camera.
- Summary (ko): 카메라로 읽는 코드로 링크 전달

QR sharing shows a code that opens a link when someone nearby scans it with a camera. A small encoder for short links lives inside the component, with no library, and the address is also shown as text for people who can't scan.

## When to use

- Passing a link to people in the same place, such as a meetup or event.
- The screen being shown is a desktop.
- Addresses that are long to type.

## When not to use

- Sending to people far away (use a share sheet).
- Addresses longer than 42 bytes (use a library or shorten the address).
- Showing only the code and hiding the address.

## Accessibility

- The QR code has role=img and a name (Meetup invite QR code).
- The same address is shown as text too.
- A white background and a 4-module quiet zone keep it readable.
- The code is at least 144px.

## Alternatives

- [Share Sheet](share-sheet.md) — Sending to apps on the device.
- [Nearby Share](nearby-share.md) — Sending straight to a nearby device.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/qr-sharing)
