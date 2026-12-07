# Skeleton · 스켈레톤

- Slug: `skeleton` · Kind: component · Category: `loading` (Loading)
- Summary: A loading state with gray shapes where the content will be.
- Summary (ko): 실제 콘텐츠 모양의 회색 자리로 보여주는 로딩 상태
- Compare: [Optimistic UI / Skeleton](../comparisons/optimistic-ui-skeleton.md), [Spinner / Skeleton](../comparisons/spinner-skeleton.md)

A skeleton shows gray blocks shaped like the real content while data loads. Showing the structure early makes the wait feel shorter and keeps the layout from jumping when content arrives.

## Origin

It means drawing only the skeleton of the content first, like a building's frame. The name spread when Luke Wroblewski introduced "skeleton screens" in 2013 as an alternative to spinners while building the mobile app Polar.

## When to use

- You load content with a predictable shape, such as cards, lists, or profiles.
- Loading takes roughly 0.3 to 3 seconds.
- You want less layout shift on first page entry.

## When not to use

- The progress can be known, as with file uploads (use a progress bar).
- A wait in a small area, such as a short process after a button press (use a spinner).
- The placeholder looks nothing like the real layout.

## Accessibility

- Hide the gray blocks with aria-hidden, and read a loading message once with role="status" instead.
- Set aria-busy on the loading area.
- The pulse animation stops with prefers-reduced-motion.

## Alternatives

- [Spinner](spinner.md) — Small areas or short processes.
- [Progress Bar](progress-bar.md) — Long tasks whose progress is known.
- [Empty State](empty-state.md) — When the loaded result is empty.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/skeleton)
