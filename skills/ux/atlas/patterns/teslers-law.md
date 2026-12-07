# Tesler's Law · 테슬러의 법칙

- Slug: `teslers-law` · Kind: concept · Category: `ux-laws` (UX laws)
- Summary: Irreducible complexity should be absorbed by the system.
- Summary (ko): 줄일 수 없는 복잡성은 시스템이 대신 떠안는다

Every product carries an inherent amount of complexity. Handling details such as current location or formatting automatically shifts that burden off the user.

## Origin

Formulated in the 1980s by Xerox PARC and Apple designer Larry Tesler: every application has an irreducible core of complexity that either the system or the user must handle.

## Example

Instead of making riders type their full pickup address, the app detects the current GPS location automatically so they only need to enter the destination.

Source: Uber Help — https://help.uber.com

## When to use

- Inputs the system can infer reliably, such as pickup location, postal code, or time zone.
- Technical details like file conversion or image resizing handled behind the scenes.
- Keeping initial setup simple while tucking advanced controls behind an optional panel.

## When not to use

- Blocking users from correcting an auto-detected value when it is wrong.
- Hiding important permissions or billing terms in the name of simplicity.
- Stripping away essential expert controls.

## Accessibility

- Display auto-filled values clearly and keep them editable with the keyboard.
- Fall back smoothly to manual input when location permission is denied.
- Announce auto-detection status via aria-live.
- Label buttons that open advanced settings clearly.

## Alternatives

- [Default Effect](default-effect.md) — Pre-filling sensible options most users want.
- [Address Form](address-form.md) — Using postal lookup to cut manual address typing.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/teslers-law)
