# Fake Urgency · 가짜 긴급함

- Slug: `fake-urgency` · Kind: concept · Category: `dark-patterns` (Dark patterns)
- Summary: A fake deadline that resets after it ends.
- Summary (ko): 끝난 뒤에도 초기화되는 가짜 마감

Fake urgency shows a countdown with no real deadline, or restarts it when time runs out, to rush people. The right way is to state the real end date and time as they are.

## Origin

Brought to wide attention as 'Countdown Timers' in Arunesh Mathur and colleagues' 2019 large-scale study of shopping dark patterns, and later listed as a distinct type in Harry Brignull's taxonomy.

## When to use

- You review the time display on sale or event banners.
- You check that a timer matches the real deadline.
- You decide how to express urgency honestly.

## When not to use

- You'd show a timer with no deadline.
- You'd restart a timer that ended.
- You'd show each person a different fake deadline.

## Accessibility

- Write the date and time in words alongside the timer.
- Don't let a timer that changes every second be read continuously via aria-live.
- Don't heighten anxiety with flashing red.
- With reduced motion, the movement stops.

## Alternatives

- [Scarcity](scarcity.md) — Stating a real limit honestly.
- [Fake Scarcity](fake-scarcity.md) — Pressuring with fake stock.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/fake-urgency)
