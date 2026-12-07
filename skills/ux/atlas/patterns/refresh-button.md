# Refresh Button · 새로고침 버튼

- Slug: `refresh-button` · Kind: component · Category: `button` (Buttons and states)
- Summary: Fetching the latest again.
- Summary (ko): 최신 내용을 다시 가져오기
- Compare: [Refresh / Undo](../comparisons/refresh-undo.md)

A refresh button fetches the latest content without leaving the screen. What is there stays while it loads, and it says when it was just updated.

## When to use

- Content that changes often, like orders and stock.
- There is no automatic update, or it is slow.
- Checking that the current value is the latest.

## When not to use

- Taking back what was just done (use undo).
- A screen that is always live.
- Typed content could be lost.

## Accessibility

- aria-busy is on while loading, and focus stays on the button.
- The result is announced with role="status" (WCAG 4.1.3).
- The icon does not spin when reduced motion is on.

## Alternatives

- [Pull to Refresh](pull-to-refresh.md) — Pulling a list by hand on a phone.
- [Undo](undo.md) — Taking back what was just done.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/refresh-button)
