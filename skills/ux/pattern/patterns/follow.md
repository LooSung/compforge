# Follow · 팔로우

- Slug: `follow` · Kind: component · Category: `reaction-share` (Reactions and sharing)
- Summary: Getting an account's new posts in the feed.
- Summary (ko): 계정의 새 글을 피드에서 받기
- Compare: [Follow / Subscribe to Notifications](../comparisons/follow-subscribe-to-notifications.md)

A follow button keeps new posts from a person or shop coming to your feed. Pressing it changes the text to "Following" to show the current state, and pressing again undoes it.

## When to use

- Collecting new posts from people, shops or topics.
- One press is enough to start.
- The follower count helps people choose.

## When not to use

- The other side must approve (add a requested state).
- People choose when to be notified (use notification settings).
- Saving a single post (use a bookmark).

## Accessibility

- The account name is in the button name ("Follow Corner Shop"), so it stands apart in lists.
- The state shows in the word "Following", not only in color.
- The result is announced with role="status".

## Alternatives

- [Notification Settings](notification-settings.md) — Setting when to be notified.
- [Wishlist / Bookmark](wishlist-bookmark.md) — Saving a single item.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/follow)
