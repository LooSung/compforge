# Callout · 콜아웃

- Slug: `callout` · Kind: component · Category: `feedback` (Notifications and feedback)
- Summary: A note or warning box inside body text.
- Summary (ko): 본문 속 참고·주의 상자

A callout sets apart something worth noticing in help or documentation with a colored box and a title. Kinds such as note, tip, and warning tell readers how important it is.

## When to use

- You stress a condition or limit in documentation or help that must not be missed.
- You show a tip apart from the flow of the text.
- You warn people before an action that's hard to undo.

## When not to use

- You're reporting the result of something just done (use a toast or alert banner).
- You'd stack several on one screen until everything looks emphasized.
- The content works fine as body text.

## Accessibility

- Use an aside with role="note" to mark supporting content within the reading flow. It's not a live notification, so don't use a live region.
- Always show a title such as Note, Tip, or Warning so the kind isn't conveyed by color alone.
- The icon is decorative, so it's aria-hidden.
- Keep a contrast of at least 4.5:1 between background and text.

## Alternatives

- [Alert Banner](alert-banner.md) — A state or announcement for the whole page.
- [Tooltip](tooltip.md) — A short explanation opened only when needed.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/callout)
