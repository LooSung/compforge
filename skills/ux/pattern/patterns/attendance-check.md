# Attendance Check · 출석 체크

- Slug: `attendance-check` · Kind: component · Category: `rewards` (Events and rewards)
- Summary: Stamp a board daily and collect a bigger reward on the last day.
- Summary (ko): 날마다 도장을 찍고 마지막 날 큰 보상을 받는 판

An event board where people stamp a week of days and collect the reward written in each. Today is highlighted, and a bigger reward on the last day keeps people coming back all week.

## When to use

- Building a habit of opening the app every day.
- Giving a small reward each day during an event.
- Using a big last-day reward to see the week through.

## When not to use

- Services with no reason to visit daily (it only brings reward-hunting visits).
- Starting over after one missed day, which piles on disappointment.
- The rewards are of no real use.

## Accessibility

- Stamps are announced with hidden text such as "Checked in", not only the ✓ shape.
- Mark today with both colour and an outline.
- After checking in, change the button text and disable it to show it is done.

## Alternatives

- [Streak](streak.md) — Showing only the days kept up, without rewards.
- [Completion Stamp](completion-stamp.md) — Marking a task done once with a stamp.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/attendance-check)
