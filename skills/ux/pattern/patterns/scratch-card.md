# Scratch Card · 스크래치 카드

- Slug: `scratch-card` · Kind: component · Category: `rewards` (Events and rewards)
- Summary: Scratch off a cover to see the result, or open it in one go.
- Summary (ko): 덮개를 긁어 결과를 확인하고 한 번에 열기도 가능

An event where people scratch a silver cover with a finger or pointer to see the result beneath. Past about half, the rest comes off on its own, and a button opens it in one go for anyone who finds scratching hard.

## When to use

- Adding the fun of scratching to see a result.
- Instant rewards after a purchase or check-in.
- The result is set and the reveal is the fun part.

## When not to use

- Information people need quickly (just show it).
- There is no alternative for people who find scratching hard (an open-all button is a must).
- Paid lottery-style scratching.

## Accessibility

- Hide the scratch surface from screen readers, and give the same result through an "Open all" button.
- Announce the result in role="status".
- Use touch-action: none so the page does not scroll while scratching.

## Alternatives

- [Prize Wheel](prize-wheel.md) — Waiting on a result with one button press.
- [Confetti](confetti.md) — Celebrating the moment the result appears.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/scratch-card)
