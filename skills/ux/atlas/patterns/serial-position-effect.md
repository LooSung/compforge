# Serial Position Effect · 계열 위치 효과

- Slug: `serial-position-effect` · Kind: concept · Category: `ux-laws` (UX laws)
- Summary: People remember the first and last items in a sequence best.
- Summary (ko): 목록에서 맨 처음과 맨 마지막 항목이 가장 잘 기억된다

Because primacy and recency anchor memory, placing core destinations at the start and end of navigation bars makes them easier to recall and reach.

## Origin

Discovered by German psychologist Hermann Ebbinghaus, who demonstrated that the first (primacy) and last (recency) items in a sequence are recalled far better than middle ones.

## Example

Pinning Home at the far left and Profile at the far right lets people rely on muscle memory without scanning the middle of the tab bar.

Source: About Instagram — https://about.instagram.com

## When to use

- Placing the most important destinations at the far left and far right of a bottom tab bar or top nav.
- Putting key takeaways at the opening and closing steps of onboarding or landing pages.
- Reducing recall load across a 4-to-5 item navigation bar.

## When not to use

- Lists with a natural chronological, alphabetical, or sequential workflow order.
- Long lists where middle items become unfindable (group or add search instead).

## Accessibility

- Keep visual order aligned with DOM and keyboard Tab order.
- Pair every tab position with a clear visible label rather than relying on spatial memory alone.

## Alternatives

- [Bottom Tab Bar](bottom-tab-bar.md) — The mobile navigation component where start-and-end placement matters most.
- [Miller's Law](millers-law.md) — Reducing memory load by chunking total item count rather than reordering.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/serial-position-effect)
