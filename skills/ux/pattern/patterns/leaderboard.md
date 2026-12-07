# Leaderboard · 순위표

- Slug: `leaderboard` · Kind: component · Category: `rewards` (Events and rewards)
- Summary: The top few, plus your own rank.
- Summary (ko): 상위 몇 명과 내 순위를 함께 보여 주는 표

A ranking that adds your own row under the top few. Even far down the list, people see where they stand without scrolling, and they can switch the period.

## When to use

- Events where many people compete on one measure, such as steps or study time.
- Showing people roughly where they rank so they take part again.
- Restarting rankings each period (this week, this month).

## When not to use

- Topics where ranking brings pressure or unease (sensitive records such as health or grades).
- Only a few take part, so last place is obvious.
- Showing real names or exact records without consent.

## Accessibility

- Use ol with li value carrying the real rank so skipped ranks are read correctly.
- Mark your row with the text "(me)", not only colour.
- The period buttons use aria-pressed to say which period is shown.

## Alternatives

- [Level Progress](level-progress.md) — Showing your own growth without comparing to others.
- [Achievement Badge](achievement-badge.md) — A reward anyone gets once they pass a bar.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/leaderboard)
