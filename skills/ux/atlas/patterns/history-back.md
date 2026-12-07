# History Back · 히스토리 뒤로 가기

- Slug: `history-back` · Kind: component · Category: `navigation` (Navigation)
- Summary: Returning to the previous screen in visit order.
- Summary (ko): 방문한 순서대로 직전 화면으로 돌아가기
- Compare: [History Back / Hierarchy Back](../comparisons/history-back-hierarchy-back.md)

History back steps backward through the chronological stack of screens the user actually visited. Whether they arrived from search, a notification, or a related item, it returns them to the exact screen they just left.

## When to use

- Users reach the same detail screen from multiple entry points such as search results, recommendations, or feeds.
- Users need to return straight to the screen, filter, or search context they just left.
- You want the in-app back control to match browser Back (history.back) and OS system back behavior.

## When not to use

- Users land directly on a deep screen from a notification or shared link with no in-app history behind it (use hierarchy back or a safe parent fallback).
- Going back after a completed checkout or submission could trigger duplicate actions or invalid state.
- Navigating up a fixed category or folder tree matters more than retracing visit order.

## Accessibility

- Name the destination in the label or aria-label (for example, "Back to Wireless Earbuds") instead of a bare "Back".
- Disable the control when history is empty, or provide a predictable parent fallback.
- In a single-page app, synchronize the stack with the browser History API so hardware and keyboard back produce the same result.
- Hide the decorative arrow icon with aria-hidden so screen readers do not announce it alongside the label.

## Alternatives

- [Hierarchy Back](hierarchy-back.md) — Moving one level up to the parent category regardless of how the user arrived.
- [Back Navigation](back-navigation.md) — Returning to a list while restoring scroll position and focus.
- [Breadcrumb](breadcrumb.md) — Showing the full hierarchy path so users can jump straight to any ancestor level.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/history-back)
