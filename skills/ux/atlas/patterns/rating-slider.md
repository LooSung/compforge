# Rating Slider · 평점 슬라이더

- Slug: `rating-slider` · Kind: component · Category: `reaction-share` (Reactions and sharing)
- Summary: Entering a satisfaction score within a range.
- Summary (ko): 범위 안에서 만족도 점수 입력

A rating slider picks a score by dragging along a range from 0 to 10. The current score floats above the handle, and words under both ends show which way the numbers go.

## When to use

- Fine-grained satisfaction, such as for a class or consultation.
- People quickly pick an approximate position.
- The meanings of both ends are clear.

## When not to use

- An exact number must be chosen (use buttons, as with NPS).
- Five levels are enough (use a star rating).
- Precision on small touch screens.

## Accessibility

- It's a native range input, so the arrow keys move it one point at a time.
- aria-valuetext reads it as, for example, 8 points.
- The score bubble is aria-hidden, since the same value is read out.
- The meanings of both ends are written as text.

## Alternatives

- [NPS Scale](nps-scale.md) — Choosing with number buttons.
- [Range Slider](range-slider.md) — Choosing two values, a minimum and a maximum.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/rating-slider)
