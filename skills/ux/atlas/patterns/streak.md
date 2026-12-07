# Streak · 연속 기록

- Slug: `streak` · Kind: component · Category: `completion` (Completion and rewards)
- Summary: A count of how many days in a row.
- Summary (ko): 며칠째 이어 가는 기록

A streak shows how many days in a row something has continued and marks this week's recorded days. Recording today makes the number hop once to show it went up.

## When to use

- Daily habits such as exercise, study, or drinking water.
- The once-a-day task is clear.
- You want to help people keep it going.

## When not to use

- Things that don't need doing every day.
- You'd use it as pressure that punishes a break.
- Designs that wipe the whole record after one missed day.

## Accessibility

- Each day is labeled recorded or not recorded in text, not left to color.
- The streak count is read via aria-live when it changes.
- The number's pop is skipped with reduced motion.
- After recording, the record today button announces its state by turning disabled and changing its text.

## Alternatives

- [Achievement Badge](achievement-badge.md) — Recording cumulative goals.
- [Progress Bar](progress-bar.md) — Progress toward a set goal.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/streak)
