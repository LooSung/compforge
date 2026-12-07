# Edge Swipe · 가장자리 스와이프

- Slug: `edge-swipe` · Kind: component · Category: `gesture` (Gestures)
- Summary: Swiping from the edge to open a menu.
- Summary (ko): 가장자리에서 밀어 메뉴 열기

An edge swipe brings a menu out with the finger when people swipe right starting at the left edge of the screen. Only drags that start within 24px of the edge count, so it doesn't clash with other sideways scrolling on the page.

## When to use

- Mobile apps with a drawer menu, such as email or messaging.
- It's offered as a shortcut alongside a menu button.
- There are no sideways gestures in the middle of the screen.

## When not to use

- Where it overlaps the operating system's back gesture (the left edge on iOS).
- There's only the gesture and no menu button.
- Desktop.

## Accessibility

- The menu button announces whether it's open with aria-expanded.
- The open menu closes with Esc or a tap outside.
- When closed, the menu is hidden, so Tab doesn't enter it.
- The current mailbox is marked with aria-current.

## Alternatives

- [Drawer](drawer.md) — A drawer opened with a menu button.
- [Swipe Navigation](swipe-navigation.md) — Flicking through screens of the same kind.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/edge-swipe)
