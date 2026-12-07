# Spinner · 스피너

- Slug: `spinner` · Kind: component · Category: `loading` (Loading)
- Summary: Waiting for a short task whose end can't be predicted.
- Summary (ko): 완료 시점을 알 수 없는 짧은 작업의 대기 상태
- Compare: [Spinner / Skeleton](../comparisons/spinner-skeleton.md)

A spinner shows, in a small area, that work is in progress when it's hard to tell how much is left. In the reload example, it changes to a result message when the work is done.

## When to use

- A refresh or a single request is being processed.

## When not to use

- Uploads or downloads whose share of completion can be calculated.

## Accessibility

- Apart from the icon's rotation, read a real waiting message as status.
- With reduced motion, the icon doesn't spin.

## Alternatives

- [Skeleton](skeleton.md) — The structure of the content being loaded is already known.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/spinner)
