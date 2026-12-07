# Star Rating · 별점

- Slug: `star-rating` · Kind: component · Category: `reaction-share` (Reactions and sharing)
- Summary: Rating with whole or half stars.
- Summary (ko): 정수·반 단위 별로 평가
- Compare: [Rating / Review](../comparisons/rating-review.md)

A star rating takes a score with five stars. Underneath it's a native radio group, so the arrow keys move the score, and when half steps are needed, each star's left and right halves can be pressed separately.

## When to use

- Overall satisfaction with a product, place, or content.
- Five levels are enough.
- It will be compared with others' ratings.

## When not to use

- Rating several aspects in detail (use rating tags or reviews).
- Finer scales such as 0 to 10 (use a rating slider).
- Only displaying a rating (use a rating badge).

## Accessibility

- Build it from a fieldset and radio buttons so the arrow keys change the score.
- Each option has a name such as 4 stars or 4.5 stars.
- The star graphics are aria-hidden, and the score is also shown in text.
- The focused star shows an outline.

## Alternatives

- [Rating Slider](rating-slider.md) — Choosing finely, such as 0 to 10.
- [Emoji Rating](emoji-rating.md) — Choosing satisfaction by facial expression.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/star-rating)
