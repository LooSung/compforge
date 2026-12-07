# Error State · 오류 화면

- Slug: `error-state` · Kind: component · Category: `empty-error` (Empty states and errors)
- Summary: Explaining a failed load and how to recover.
- Summary (ko): 콘텐츠를 불러오지 못했을 때 오류와 복구 방법을 안내하는 화면

When the request for a list or detail screen fails, an error state says which task ran into a problem and lets people try again on the same screen.

## When to use

- A temporary failure keeps the main content from showing.

## When not to use

- The request succeeded but there's really no data.
- Only a specific field needs fixing.

## Accessibility

- Show the error title and guidance as text, and announce retrying in a live region.
- Keep focus on the button while retrying, and block duplicate requests.

## Alternatives

- [Empty State](empty-state.md) — The request succeeded and there's nothing to show.
- [Alert Banner](alert-banner.md) — A partial failure where the rest of the content can still be browsed.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/error-state)
