# Non-modal Popup · 팝업

- Slug: `popup` · Kind: component · Category: `overlay` (Overlays)
- Summary: A small notice that does not block the page.
- Summary (ko): 뒤 화면을 막지 않는 작은 안내 창
- Compare: [Non-modal Popup / Modal Dialog](../comparisons/non-modal-popup-modal-dialog.md)

A non-modal popup opens a small window at one side while the page behind stays usable. People can go on without reading it, or put it away with close or not today.

## When to use

- Notices that can be skipped, like events and coupons.
- Not stopping what people are doing.
- A notice that shows for a while until it is put away.

## When not to use

- An answer is needed (use a modal dialog).
- It covers an important action, like the pay button.
- Stacking several on every visit.

## Accessibility

- role="dialog" is linked to a title, and aria-modal is not used.
- It does not take focus when it opens, and Escape inside it closes it.
- Focus moves to a button that is left after closing (WCAG 2.4.3).

## Alternatives

- [Modal Dialog](modal-dialog.md) — Stopping until there is an answer.
- [Popover](popover.md) — Extra information beside a button.
- [Alert Banner](alert-banner.md) — Saying it in its own place on the page.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/popup)
