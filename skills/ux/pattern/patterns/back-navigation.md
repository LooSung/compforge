# Back Navigation · 뒤로 가기

- Slug: `back-navigation` · Kind: component · Category: `navigation` (Navigation)
- Summary: Going back to where you were, with the list's scroll restored.
- Summary (ko): 이전 위치로 돌아가고 목록의 스크롤 위치를 복원
- Compare: [Close / Back](../comparisons/close-back.md)

Back navigation restores the scroll position and opened item when people return from a detail screen to a list, so they continue instead of searching again from the top.

## When to use

- Screens where people repeatedly open an item from a list and come back.
- The list is long and it's easy to lose your place.
- A single-page app redraws screens.

## When not to use

- There are several places to go back to, which are hard to name (leave it to the browser's Back).
- The list changes a lot in the meantime (suggest refreshing).
- One-screen flows.

## Accessibility

- Name the back button for where it goes, such as "Back to list".
- On return, restore the scroll position and move focus to the item that was opened.
- Use it together with the address history so the result matches the browser's Back.
- Focus with preventScroll so the screen doesn't jump while restoring the position.

## Alternatives

- [History Back](history-back.md) — Returning along the chronological visit stack across entry points.
- [Hierarchy Back](hierarchy-back.md) — Moving one level up to the structural parent regardless of entry path.
- [Breadcrumb](breadcrumb.md) — Going up a level.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/back-navigation)
