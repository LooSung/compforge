# Empty State · 빈 화면

- Slug: `empty-state` · Kind: component · Category: `empty-error` (Empty states and errors)
- Summary: Explaining why there's nothing to show and what to do next.
- Summary (ko): 보여줄 내용이 없을 때 이유와 다음 행동을 안내하는 화면

An empty state doesn't leave a blank space when a list or search has no results; it explains why it's empty and what people can do next.

## When to use

- You prompt first-time users toward their first action.
- A search or filter finds nothing and people should change the conditions.
- Being empty is good news, as when every task is done.

## When not to use

- The data is still loading (use a skeleton).
- It's empty because of an error and you'd hide the reason.
- Several buttons compete to prompt an action.

## Accessibility

- Illustrations and icons are decorative, so hide them with aria-hidden.
- Keep the title and description as plain text so screen readers read them in order.
- Offer the main action as a real &lt;button> or &lt;a> so it's keyboard accessible.

## Alternatives

- [Skeleton](skeleton.md) — The loading state.
- [Error State](error-state.md) — An error keeps the content from showing.
- [Alert Banner](alert-banner.md) — A partial failure where the rest of the content can still be browsed.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/empty-state)
