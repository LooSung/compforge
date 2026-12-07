# Rating Badge · 평점 배지

- Slug: `rating-badge` · Kind: component · Category: `reaction-share` (Reactions and sharing)
- Summary: A rating and review count summed up on a card.
- Summary (ko): 카드에서 평점과 평가 개수 요약

A rating badge adds one star, the rating, and the review count to a card or list. Showing the count tells a 4.9 from 7 reviews apart from a 4.6 from 1,284.

## When to use

- Product or shop cards and search results.
- You show the rating as a basis for sorting or comparison.
- The rating must fit in a tight spot.

## When not to use

- The score distribution matters (use a rating summary).
- You'd show the rating without the review count.
- Collecting ratings (use a star rating).

## Accessibility

- Screen readers hear one sentence, such as Rated 4.6 out of 5, 1,284 reviews.
- The star symbol and numbers are aria-hidden.
- Numbers line up with tabular-nums.
- Sort buttons announce the current order with aria-pressed.

## Alternatives

- [Rating Summary](rating-summary.md) — Also showing the distribution.
- [Badge](badge.md) — Showing a state or count.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/rating-badge)
