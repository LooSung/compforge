# Maintenance Page · 점검 중

- Slug: `maintenance-page` · Kind: component · Category: `empty-error` (Empty states and errors)
- Summary: The schedule for planned maintenance.
- Summary (ko): 서비스 점검 일정 안내

A maintenance page says when planned maintenance started, when it ends, and how long is left while the service is unavailable. People can ask to be notified when it's over, so they don't have to keep refreshing.

## When to use

- The service stops at a time set in advance.
- The end time is known.
- There's a way to notify people when maintenance ends.

## When not to use

- Unexpected outages (use a status page and an error state).
- Only some features stop (announce it with an alert banner).
- Deployments that finish in seconds.

## Accessibility

- Show times with a time element and a dateTime value, converted to the viewer's time zone.
- The progress bar has role="progressbar" and aria-valuenow, and the time left is also shown in words.
- After signing up for a notice, the button text changes to the result ("We'll email you when it's over").
- The server sends a 503 status code with a Retry-After header.

## Alternatives

- [Alert Banner](alert-banner.md) — Announcing maintenance in advance, or when only some features stop.
- [Error State](error-state.md) — Unexpected outages.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/maintenance-page)
