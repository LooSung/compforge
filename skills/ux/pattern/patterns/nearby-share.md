# Nearby Share · 근처 공유

- Slug: `nearby-share` · Kind: component · Category: `reaction-share` (Reactions and sharing)
- Summary: Sending straight to a nearby device.
- Summary (ko): 가까운 기기로 바로 보내기

Nearby share lists devices one by one as they're found, waits for the other person to accept once one is chosen, and then reports whether it was sent or declined. The operating system does the discovery; this component is the screen that shows its results.

## When to use

- Sending photos or files to the device of someone nearby.
- Sending at close range without the internet.
- The recipient must accept.

## When not to use

- People far away (use send/forward).
- Merely imitating it on the web, where the app can't know the device list.
- Designs that send without acceptance.

## Accessibility

- The searching notice is announced with aria-live.
- Each device button has a name, with its state connected through aria-describedby.
- Other device buttons are disabled while waiting.
- The appearing effect is skipped with reduced motion.

## Alternatives

- [QR Sharing](qr-sharing.md) — Passing a link by camera.
- [Share Sheet](share-sheet.md) — Using the device's own share feature.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/nearby-share)
