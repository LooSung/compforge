# Written Review · 리뷰

- Slug: `written-review` · Kind: component · Category: `reaction-share` (Reactions and sharing)
- Summary: Writing about an experience along with a star rating.
- Summary (ko): 별점과 함께 경험을 글로 남기기
- Compare: [Rating / Review](../comparisons/rating-review.md)

A written review form takes a star rating and a review together. It shows the length rule and current character count while people type, and on submit it checks the form and moves focus to the first problem.

## When to use

- Reviews after a purchase or visit.
- Collecting experiences that help others.
- A star rating alone doesn't say why.

## When not to use

- Quick satisfaction surveys (use an emoji rating).
- Designs that block the button until people write.
- Making a review mandatory to move on.

## Accessibility

- The rating is a group of radio buttons, and a missing rating's error is connected to the fieldset.
- The text field ties its rules and character count with aria-describedby.
- On submit, focus moves to the first problem.
- The button can always be pressed, so it tells people what's missing.

## Alternatives

- [Rating Tags](rating-tags.md) — Collecting reasons as chips instead of text.
- [Star Rating](star-rating.md) — Collecting only a score.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/written-review)
