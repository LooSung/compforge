# Close Button · 닫기 버튼

- Slug: `close-button` · Kind: component · Category: `button` (Buttons and states)
- Summary: The X that puts away what is open.
- Summary (ko): 떠 있는 창을 치우는 X 버튼
- Compare: [Close / Back](../comparisons/close-back.md)

A close button is an X in the corner of a window or notice that puts it away. It does not change screens; what was underneath comes back. It does not mean save or cancel.

## When to use

- Putting away a modal, bottom sheet or banner.
- Notices that are done once read.
- A visible button besides other ways to close.

## When not to use

- Going back to the previous screen (use back navigation).
- Choosing between saving and throwing away.
- Making it faint or tiny so it is hard to find.

## Accessibility

- The X is decorative and the button has a name in words, like "Close coupon notice".
- The press area is 40px, so it is easy to press in a corner (WCAG 2.5.8).
- Focus moves to the next button after closing (WCAG 2.4.3).

## Alternatives

- [Back Navigation](back-navigation.md) — Going back to the previous screen.
- [Swipe to Dismiss](swipe-to-dismiss.md) — Pushing it away by hand.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/close-button)
