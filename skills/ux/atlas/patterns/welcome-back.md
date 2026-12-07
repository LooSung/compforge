# Welcome Back · 복귀 환영

- Slug: `welcome-back` · Kind: component · Category: `leave-return` (Leaving and returning)
- Summary: Shows someone back after a while what changed and what they were in the middle of.
- Summary (ko): 오랜만에 온 사람에게 그사이 바뀐 점과 하던 일을 보여 줌

A card for someone returning after some time away. It lists in two or three lines what changed for them meanwhile, with a button to pick up the one thing they left unfinished and a button to close the card.

## When to use

- Someone comes back after several weeks away.
- Things changed for them meanwhile, such as replies, new posts or new lessons.
- There is clearly one thing they left unfinished.

## When not to use

- Showing it every time to people who visit daily.
- The only news is a general announcement (use What's New).
- Showing it as a modal that blocks what they came back to do.

## Accessibility

- Make the card a region named by its greeting so it is easy to find on arrival.
- Keep the card in the page flow and don't force focus onto it.
- Let people close it at any time with a close button, and don't show it again once closed.

## Alternatives

- [Resume Prompt](resume-prompt.md) — Picking up the last task without a summary of changes.
- [What's New](whats-new.md) — Announcing the same new feature to everyone.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/welcome-back)
