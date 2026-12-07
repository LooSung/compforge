# Optimistic UI · 낙관적 업데이트

- Slug: `optimistic-ui` · Kind: component · Category: `loading` (Loading)
- Summary: Showing the result before the response.
- Summary (ko): 응답 전에 결과부터 보여 주기
- Compare: [Optimistic UI / Skeleton](../comparisons/optimistic-ui-skeleton.md)

Optimistic UI assumes success and shows the result before the server responds. If the request fails, it reverts to the original state and says so briefly. Actions that rarely fail, such as a like, feel instant.

## When to use

- Light actions that almost always succeed, such as likes, bookmarks, or checks.
- Waiting for the response makes it feel slow.
- Actions that are easy to revert if they fail.

## When not to use

- Actions that only mean something once confirmed, such as payments or transfers.
- Actions whose values come back changed from the server (issuing an order number, for example).
- Actions that fail often (constant reverting is more confusing).

## Accessibility

- The button's aria-pressed changes immediately, so screen readers read the new state at once.
- If it fails, a role="status" message ("Couldn't save your like") explains why it reverted.
- Don't convey failure only by the number going back.
- With React 19's useOptimistic, the value settles naturally on the confirmed one when the request ends.

## Alternatives

- [Spinner](spinner.md) — People must wait until the result is confirmed.
- [Undo](undo.md) — Applying first but giving people a chance to cancel themselves.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/optimistic-ui)
