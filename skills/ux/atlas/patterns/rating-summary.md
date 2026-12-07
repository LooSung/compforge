# Rating Summary · 평점 요약

- Slug: `rating-summary` · Kind: component · Category: `reaction-share` (Reactions and sharing)
- Summary: An average and distribution bars by score.
- Summary (ko): 평균과 점수별 분포 막대

A rating summary shows the average score, the total number of reviews, and distribution bars by score. Pressing a bar filters reviews to that score, and each bar has its count in text so it reads without the graphic.

## When to use

- Detail screens with many reviews, such as products or apps.
- The average alone is hard to judge by.
- People want to see low-score reviews first.

## When not to use

- There are only a few reviews (a rating badge is enough).
- Tight spots such as cards (use a rating badge).
- Places where the text matters more than the score.

## Accessibility

- Bar buttons are aria-pressed, and their names include the score and count.
- The bar graphics are aria-hidden.
- The filtered state is announced in a role=status message.
- Counts use tabular-nums to line up the digits.

## Alternatives

- [Rating Badge](rating-badge.md) — Showing it briefly on a card.
- [Filter Chip](filter-chip.md) — Filtering by conditions other than score.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/rating-summary)
