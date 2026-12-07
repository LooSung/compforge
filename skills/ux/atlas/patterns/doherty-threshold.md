# Doherty Threshold · 도허티 임계

- Slug: `doherty-threshold` · Kind: concept · Category: `ux-laws` (UX laws)
- Summary: Responses under 400ms keep focus unbroken.
- Summary (ko): 0.4초 안에 반응해야 몰입이 끊기지 않는다

Productivity rises sharply when an interface responds within 400ms. Optimistic updates and immediate feedback prevent users from losing flow while background requests finish.

## Origin

Named after IBM researcher Walter J. Doherty's 1982 finding that productivity and focus rise sharply when system response times stay under 400ms.

## Example

Sent messages appear in the channel immediately while syncing quietly in the background. Responding well under 400ms keeps conversation flow uninterrupted.

Source: Slack Help Center — https://slack.com/help

## When to use

- High-frequency actions such as sending chat messages, liking posts, or toggling tasks.
- Operations that may exceed 400ms, paired with immediate skeletons or progress cues.
- Autocomplete search and instant list filtering.

## When not to use

- Payments or transfers that must never appear complete before server confirmation.
- Showing optimistic success without a clear rollback and retry message on failure.
- Adding long decorative animations that delay visible feedback.

## Accessibility

- Announce send failures and retry actions with role="alert" if an optimistic update fails.
- Communicate pending sync state in text or aria-live, not only via reduced opacity.
- Respect prefers-reduced-motion even for quick transitions.
- Keep focus stable during rapid repeated actions.

## Alternatives

- [Optimistic UI](optimistic-ui.md) — Updating the screen before the server replies.
- [Skeleton](skeleton.md) — Bridging waits longer than 400ms smoothly.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/doherty-threshold)
