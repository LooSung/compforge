# Recently Viewed · 최근 본 항목

- Slug: `recently-viewed` · Kind: component · Category: `search-discovery` (Search and discovery)
- Summary: Opened items, collected automatically.
- Summary (ko): 열어 본 항목을 자동으로 모음
- Compare: [Recently Viewed / Wishlist](../comparisons/recently-viewed-wishlist.md)

Recently viewed collects the products or posts people opened so they can go back. The last one comes first, seeing one again moves it to the front, and the history can be cleared.

## When to use

- Going between products to compare them.
- The name is unknown, so searching again is hard.
- Picking up what was seen yesterday.

## When not to use

- Collecting only items people chose (use a wishlist).
- The history cannot be cleared on a shared device.
- Services showing sensitive content.

## Accessibility

- It is a list (ul) tied to its heading, so the number of items is known.
- The clear button says what it clears ("Clear recently viewed").
- When empty, text says so in place of a blank.

## Alternatives

- [Wishlist / Bookmark](wishlist-bookmark.md) — Collecting items people chose.
- [Recent Searches](recent-searches.md) — Using past search words again.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/recently-viewed)
