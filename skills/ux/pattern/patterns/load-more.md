# Load More · 더 보기 버튼

- Slug: `load-more` · Kind: component · Category: `navigation` (Navigation)
- Summary: Press to see more.
- Summary (ko): 눌러서 이어 보기

Load more appends the next batch only when people press the button at the end of the list. It shows how many items they've seen out of the total, and moves focus to the first new item so reading continues.

## When to use

- Lists with a known total, such as products or reviews.
- There's a footer or other content below the list.
- You let people decide themselves whether to see more.

## When not to use

- A feed browsed endlessly (use infinite scroll).
- People need to jump to a specific page (use pagination).
- There are only a few items (show them all).

## Accessibility

- Put the shown and total counts in the button name, such as "(6/24)".
- After loading, move focus to the first new item so keyboard users don't start over from the top.
- While loading, the button changes to "Loading" and turns off.
- Remove the button once everything is shown.

## Alternatives

- [Infinite Scroll](infinite-scroll.md) — Feeds browsed continuously.
- [Pagination](pagination.md) — Remembering a position by page number.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/load-more)
