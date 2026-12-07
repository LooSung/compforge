# Completion Stamp · 완료 스탬프

- Slug: `completion-stamp` · Kind: component · Category: `completion` (Completion and rewards)
- Summary: Stamping a finished card.
- Summary (ko): 끝낸 카드에 도장 찍기

A completion stamp presses down on a finished mission card or coupon at a slight angle. It comes down slightly large and settles in place like ink on paper, and completion is also stated in words.

## When to use

- Screens where a paper metaphor fits, such as missions, coupons, or stamp cards.
- Finished cards stay in the list as they are.
- Moments of light reward.

## When not to use

- Approval marks on serious work documents.
- It would cover text and make it hard to read.
- It would stamp several cards at once.

## Accessibility

- The stamp is aria-hidden, and completion is announced with a role=status message.
- It has pointer-events: none, so it doesn't block the card's buttons.
- With reduced motion, it appears at once without coming down.
- Keep enough contrast between the stamp color and the background.

## Alternatives

- [Success Checkmark](success-checkmark.md) — Reporting with a check instead of a stamp.
- [Achievement Badge](achievement-badge.md) — Displaying achievements.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/completion-stamp)
