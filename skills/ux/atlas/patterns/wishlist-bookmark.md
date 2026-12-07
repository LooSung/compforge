# Wishlist / Bookmark · 찜과 북마크

- Slug: `wishlist-bookmark` · Kind: component · Category: `reaction-share` (Reactions and sharing)
- Summary: Saving items to your own list to see later.
- Summary (ko): 나중에 볼 항목을 내 목록에 저장
- Compare: [Bookmark / Like](../comparisons/bookmark-like.md), [Like / Wishlist](../comparisons/like-wishlist.md), [Recently Viewed / Wishlist](../comparisons/recently-viewed-wishlist.md), [Save / Download](../comparisons/save-download.md), [Wishlist / Cart](../comparisons/wishlist-cart.md)

A wishlist or bookmark toggle saves a product or post to a list only you see. Unlike a public like, it goes into your list, so it shows the list count and a short confirmation.

## When to use

- Services where people compare and choose later, such as shopping or places to stay.
- Content that's hard to find again.
- The list can be viewed separately.

## When not to use

- Agreement visible to others (use a like).
- There's nowhere to see what was saved.
- A different buying step, such as the cart.

## Accessibility

- Along with aria-pressed, put the product name and Save or Remove in the name.
- The result is announced with role=status.
- The heart is aria-hidden.
- The button has a white background so it shows over photos too.

## Alternatives

- [Like Button](like-button.md) — Agreeing publicly.
- [Micro-interaction](micro-interaction.md) — The small reaction of the save button.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/wishlist-bookmark)
