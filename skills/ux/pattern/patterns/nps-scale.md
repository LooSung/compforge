# NPS Scale · NPS 점수

- Slug: `nps-scale` · Kind: component · Category: `reaction-share` (Reactions and sharing)
- Summary: Asking how likely people are to recommend, from 0 to 10.
- Summary (ko): 0~10점 추천 의향 묻기

An NPS scale asks how likely people are to recommend something to a friend on a scale of 0 to 10. All scores look the same before a choice so none is nudged, and only one follow-up question matching the score is asked.

## When to use

- You check likelihood to recommend the whole service periodically.
- You want to ask once why after the score.
- You compare trends with the same question.

## When not to use

- Satisfaction with one feature (use was this helpful or a star rating).
- Before people have tried it, such as right after sign-up.
- Popups that ask again and again.

## Accessibility

- Build it from a fieldset and radio buttons so the arrow keys change the score.
- The meanings of both ends (Not at all, Very likely) are written as text.
- The chosen score shows with both color and fill.
- The follow-up question connects to its input with a label.

## Alternatives

- [Rating Slider](rating-slider.md) — Choosing by dragging along a range.
- [Thumbs Feedback](thumbs-feedback.md) — Two answers are enough.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/nps-scale)
