# Repost · 리포스트

- Slug: `repost` · Kind: component · Category: `reaction-share` (Reactions and sharing)
- Summary: Sharing an existing post again in your feed.
- Summary (ko): 기존 게시물을 내 피드에 다시 공유

Pressing repost opens a menu with two choices: repost as is, or quote it with your own words. If it's already reposted, the same menu undoes it.

## When to use

- Feed-based services with followers.
- Showing someone else's post to your own followers.
- Reposting with your own comment added.

## When not to use

- Sending only to specific people (use send/forward).
- Services without a feed.
- Designs that post in one tap, inviting mistakes.

## Accessibility

- The button has aria-haspopup=menu and aria-expanded.
- When the menu opens, focus goes to the first item, and Esc closes it.
- The button name includes Repost and the count.
- The result is announced with role=status.

## Alternatives

- [Send / Forward](send-forward.md) — Sending to specific people.
- [Share Sheet](share-sheet.md) — Sending outside the app.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/repost)
