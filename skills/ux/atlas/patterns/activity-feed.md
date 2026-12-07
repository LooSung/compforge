# Activity Feed · 활동 피드

- Slug: `activity-feed` · Kind: component · Category: `list-table` (Lists and tables)
- Summary: A record of who did what and when, newest first.
- Summary (ko): 누가 언제 무엇을 했는지 시간순으로 쌓은 기록

An activity feed stacks what teammates did as "who, what, when" sentences, newest first. New activity does not push the list; a button announces it and adds it on top when pressed.

## When to use

- Showing who did what and when in a collaboration tool.
- Catching up at once on what changed while you were away.
- Keeping a change record for each document or project.

## When not to use

- Records that follow set steps, such as orders and deliveries (use a timeline).
- Collecting only notifications sent to you (use a notification center).
- Entries so frequent that the meaningful ones get buried (group or filter them).

## Accessibility

- New activity does not push the list being read; a button announces it and adds it when pressed.
- After adding new activity, move focus to the top item to show what is new.
- Avatar initials are decorative and hidden; the name is read within the sentence.

## Alternatives

- [Timeline](timeline.md) — Showing set steps in time order.
- [Notification Center](notification-center.md) — Collecting only the news meant for you.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/activity-feed)
