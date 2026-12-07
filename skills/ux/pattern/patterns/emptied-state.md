# Emptied State · 삭제 직후 빈 화면

- Slug: `emptied-state` · Kind: component · Category: `empty-error` (Empty states and errors)
- Summary: What happens after the last item is removed, and what to do next.
- Summary (ko): 마지막 항목을 지운 뒤의 상태와 다음 행동

When removing the last item empties a list, an emptied state says what was just removed and offers undo and a next action. Unlike a list that started empty, it makes clear this is the result of what people just did.

## When to use

- The last item was removed from a cart, folder, or playlist.
- It may have been removed by mistake.
- There's a natural next action after emptying (continue shopping).

## When not to use

- Screens empty from the start (use an empty state).
- It's empty because every task is done (use all caught up).
- Irreversible deletion (ask first with a confirmation dialog).

## Accessibility

- The removed item and its button disappear, so move focus to the empty state's heading.
- Put the removed item's name in the description to say what's gone.
- Undoing returns focus to the item's remove button.
- The next action is a real link, so default behavior such as opening in a new tab works.

## Alternatives

- [Undo](undo.md) — Undoing a deletion while the list still has items.
- [All Caught Up](all-caught-up.md) — It's empty because everything was handled.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/emptied-state)
