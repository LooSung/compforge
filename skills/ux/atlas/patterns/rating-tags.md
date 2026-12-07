# Rating Tags · 평가 태그

- Slug: `rating-tags` · Kind: component · Category: `reaction-share` (Reactions and sharing)
- Summary: Choosing reasons along with a star rating.
- Summary (ko): 별점과 함께 평가 이유를 고르기

Rating tags let people press reason chips such as Friendly or Fast after choosing a star rating. High scores show what went well and low scores what fell short, and writing stays optional.

## When to use

- Services where reasons fall into a few kinds, such as taxis or delivery.
- You want reasons quickly, in one go.
- You collect reasons for statistics.

## When not to use

- Reasons are too varied to fit in chips (use reviews).
- You'd show the same chips regardless of score.
- Choosing a chip would be required to move on.

## Accessibility

- Chips are aria-pressed toggles that also show a check when chosen.
- The chip group is named, such as What went well.
- The rating is radio buttons, chosen with the keyboard.
- When the score crosses between good and bad, the chosen chips are cleared.

## Alternatives

- [Written Review](written-review.md) — Collecting details in writing.
- [Filter Chip](filter-chip.md) — Chips that filter a list.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/rating-tags)
