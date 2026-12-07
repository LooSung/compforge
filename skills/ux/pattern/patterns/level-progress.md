# Level Progress · 레벨 진행

- Slug: `level-progress` · Kind: component · Category: `rewards` (Events and rewards)
- Summary: Your level now and the XP left to the next one.
- Summary (ko): 지금 레벨과 다음 레벨까지 남은 경험치

The current level and the XP filled toward the next, shown as a bar and numbers. Each activity fills the bar; when it fills, the level goes up and the leftover XP carries over.

## When to use

- Services that give XP for regular activity such as reviews and photos.
- Showing how far it is to the next step so people do a little more.
- Each level brings different perks.

## When not to use

- Levels bring no perks (the number just grows without meaning).
- One-off tasks (use a progress bar).
- Competing against others (use a leaderboard).

## Accessibility

- Give the bar role="progressbar" with the current value, goal and remainder in aria-valuetext.
- Announce a level up once as a status message.
- Show numbers such as "320 / 500 XP" along with the bar colour.

## Alternatives

- [Progress Bar](progress-bar.md) — Showing how much of one task is done.
- [Leaderboard](leaderboard.md) — Showing standing against others.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/level-progress)
