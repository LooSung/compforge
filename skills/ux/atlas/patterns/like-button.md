# Like Button · 좋아요

- Slug: `like-button` · Kind: component · Category: `reaction-share` (Reactions and sharing)
- Summary: Pressing to leave a reaction.
- Summary (ko): 눌러서 반응 남기기
- Compare: [Bookmark / Like](../comparisons/bookmark-like.md), [Like / Reaction](../comparisons/like-reaction.md), [Like / Wishlist](../comparisons/like-wishlist.md)

A like button leaves a public reaction with a heart and updates the count at once. It applies the change before the server responds and reverts if it fails, and the heart pops only when turned on.

## When to use

- Lightly agreeing with a post or comment.
- The number of people who pressed it matters.
- It turns on and off in one press.

## When not to use

- Saving just for yourself (use a wishlist or bookmark).
- Several feelings must be told apart (use emoji reactions).
- A rating score is needed (use a star rating).

## Accessibility

- Announce the pressed state with aria-pressed.
- The button name includes Like and the count.
- The heart graphic is aria-hidden.
- The pop effect is skipped with reduced motion.

## Alternatives

- [Wishlist / Bookmark](wishlist-bookmark.md) — Saving to your own list to see later.
- [Emoji Reaction](emoji-reaction.md) — Reacting with several feelings.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/like-button)
