# Emoji Rating · 이모지 평가

- Slug: `emoji-rating` · Kind: component · Category: `reaction-share` (Reactions and sharing)
- Summary: Rating satisfaction with ordered faces.
- Summary (ko): 만족도를 순서 있는 얼굴로 입력

An emoji rating takes satisfaction with five faces in order, from frowning to smiling. Each face has a word name from very dissatisfied to very satisfied, so its meaning is clear without reading the face.

## When to use

- Satisfaction with a single experience, such as a delivery or support chat.
- A light, quick response is needed.
- Five levels are enough.

## When not to use

- A precise score is needed (use NPS or a rating slider).
- Serious medical or financial consultations.
- Without words, where facial expressions may read differently across cultures.

## Accessibility

- They're radio buttons chosen with the arrow keys, named from Very dissatisfied to Very satisfied.
- The face graphics are aria-hidden.
- The chosen face shows with both color and size.
- The chosen result is shown in text too.

## Alternatives

- [Star Rating](star-rating.md) — Used as a public rating.
- [Thumbs Feedback](thumbs-feedback.md) — Two options are enough.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/emoji-rating)
