# All Caught Up · 모두 완료

- Slug: `all-caught-up` · Kind: component · Category: `empty-error` (Empty states and errors)
- Summary: Saying there's nothing left to do and no new notifications.
- Summary (ko): 남은 할 일이나 새 알림이 없음을 안내

When every notification or task is handled and the list is empty, all caught up says the work is done instead of feeling like something is missing. It also says when and where new items will appear.

## When to use

- Lists whose goal is to be emptied, such as notifications, inboxes, or to-do lists.
- People emptied it by handling items themselves.
- You can say when new items will appear.

## When not to use

- New users' screens with no items from the start (use an empty state).
- The last item was just deleted and needs a chance to undo (use an emptied state).
- Loading failed and it only looks empty (use an error state).

## Accessibility

- Announce that the list is all clear with role="status".
- The check mark is decorative, so it's aria-hidden, and the title carries the meaning.
- Put the item title in each dismiss button's name ("Dismiss Your order has shipped") to tell the buttons apart.
- View past notifications lets people go back to items they handled.

## Alternatives

- [Empty State](empty-state.md) — A screen used for the first time.
- [Emptied State](emptied-state.md) — It's empty because the last item was deleted.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/all-caught-up)
