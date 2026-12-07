# Thumbs Feedback · 도움이 됐나요

- Slug: `thumbs-feedback` · Kind: component · Category: `reaction-share` (Reactions and sharing)
- Summary: Rating whether it helped with yes or no.
- Summary (ko): 도움 여부를 네·아니요로 평가

Thumbs feedback asks at the end of a help article whether it helped. Yes ends with a thank-you, and only No shows reason chips, so most people answer in one tap.

## When to use

- Below help articles, FAQs, or AI answers.
- You want to know whether an article solved the problem.
- You look for articles to improve.

## When not to use

- Satisfaction surveys that need a score (use a star rating or NPS).
- At the end of every screen.
- A reason must always be collected.

## Accessibility

- The question is a heading connected as the region's name.
- Reason chips are aria-pressed toggles.
- The thank-you message is announced with role=status.
- Yes and No are written next to the icons.

## Alternatives

- [NPS Scale](nps-scale.md) — Collecting likelihood to recommend as a score.
- [Rating Tags](rating-tags.md) — Letting people choose reasons as chips.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/thumbs-feedback)
