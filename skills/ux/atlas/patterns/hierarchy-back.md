# Hierarchy Back · 계층 뒤로 가기

- Slug: `hierarchy-back` · Kind: component · Category: `navigation` (Navigation)
- Summary: Moving one level up in the hierarchy, regardless of how you arrived.
- Summary (ko): 진입 경로와 무관하게 현재 화면의 상위 계층으로 이동
- Compare: [Breadcrumb / Hierarchy Back](../comparisons/breadcrumb-hierarchy-back.md), [History Back / Hierarchy Back](../comparisons/history-back-hierarchy-back.md)

Hierarchy back (Up navigation) moves strictly one level up in the app's information architecture regardless of the entry path. Even when a user lands on a deep screen from a notification or shared link, it takes them cleanly to the parent category or list.

## When to use

- Users often land directly on a deep screen from push notifications, shared links, or external search.
- The product has a clear parent-child information architecture such as settings, folders, or shopping categories.
- You want to keep users browsing parent lists inside the app rather than exiting to the previous site.

## When not to use

- Users are comparing items back and forth from filtered search results where chronological history back feels natural.
- An item belongs to multiple categories equally, making a single parent ambiguous.
- The navigation structure is flat with no meaningful parent-child hierarchy.

## Accessibility

- Name the parent destination explicitly (for example, "Go up to Earbuds") rather than a generic "Back".
- Hide or disable the control once the user reaches the root screen to prevent no-op interactions.
- Show the parent screen name visually so users can tell it navigates up the hierarchy rather than matching browser Back.
- Hide the decorative arrow symbol with aria-hidden so assistive technologies do not read it twice.

## Alternatives

- [History Back](history-back.md) — Returning along the user's chronological visit stack instead of the hierarchy.
- [Breadcrumb](breadcrumb.md) — Displaying multiple ancestor levels at once so users can jump straight to any parent.
- [Back Navigation](back-navigation.md) — Returning to a list while restoring scroll position and focus.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/hierarchy-back)
