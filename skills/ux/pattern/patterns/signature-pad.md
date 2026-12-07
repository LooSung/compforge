# Signature Pad · 서명 패드

- Slug: `signature-pad` · Kind: component · Category: `special-input` (Special input)
- Summary: A signature drawn by hand.
- Summary (ko): 손으로 그리는 서명

A signature pad takes a signature drawn with a finger or mouse inside a box and keeps it as an image. People can clear and redraw it, and those who find drawing hard can type their name instead.

## When to use

- Places that need a signature, such as contracts, consent forms, or delivery receipts.
- People sign directly on a tablet or phone.
- The signature image must be attached to a document.

## When not to use

- Signatures that need legal force (use certified e-signatures or identity verification).
- A consent checkbox is enough.
- You'd take only a signature with no alternative input.

## Accessibility

- The canvas has role="img" and announces its state: "Signature, empty" or "Signature, signed".
- Offer a typed-name alternative on the same screen for people who can't draw.
- Pointer capture keeps the line from breaking outside the box, and touch-action is turned off so it doesn't clash with touch scrolling.
- Keep the done button off until there's a signature.

## Alternatives

- [Checkbox](checkbox.md) — When consent alone is enough.
- [Text Field](text-field.md) — Typing a name instead.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/signature-pad)
