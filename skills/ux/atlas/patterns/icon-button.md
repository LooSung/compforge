# Icon Button · 아이콘 버튼

- Slug: `icon-button` · Kind: component · Category: `button` (Buttons and states)
- Summary: A button with an icon and no text.
- Summary (ko): 글자 없이 아이콘만 있는 버튼

An icon button is a small button that shows its action with an icon instead of words. Its name is given to assistive technology, and the same name appears as a tooltip on hover or keyboard focus.

## When to use

- Actions with widely known icons, such as share, save, or delete.
- Space is tight, as in cards or toolbars.
- The same action repeats in every list item.

## When not to use

- The icon alone doesn't make the meaning clear (use a text button).
- The most important action on the screen (use a primary button with text).
- It turns a state on and off (use a toggle button).

## Accessibility

- Give it a name with aria-label, and connect the same text as role="tooltip" through aria-describedby.
- The tooltip appears on both hover and keyboard focus.
- The icon is aria-hidden, and the pressable area stays 40×40px.
- Results are announced in a separate status message.

## Alternatives

- [Button](button.md) — The meaning must be clear in words.
- [Tooltip](tooltip.md) — Explaining an element that isn't a button.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/icon-button)
