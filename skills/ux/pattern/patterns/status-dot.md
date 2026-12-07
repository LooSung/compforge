# Status Dot · 상태 점

- Slug: `status-dot` · Kind: component · Category: `indicator` (Indicators)
- Summary: Success, warning, and error as colored dots.
- Summary (ko): 성공, 경고, 오류를 색 점으로

A status dot shows the state of a service or task with a green, yellow, or red dot and a short word. It never relies on color alone; the word is always there.

## When to use

- States fall into a few kinds, as for servers, integrations, or deployments.
- People need to scan states at a glance in a list.
- Space is tight.

## When not to use

- A problem that needs a detailed explanation (use an alert banner).
- Whether people are online (use presence).
- Color would be the only distinction.

## Accessibility

- The dot is decorative, so it's aria-hidden, and the state is shown in a word (OK, Delayed, Down).
- The down state adds an outer ring, distinguishing it by shape, not color.
- On a dashboard where states change, announce changed items in a live region.
- Keep the contrast of the dot and text.

## Alternatives

- [Tag](tag.md) — Marking a category.
- [Alert Banner](alert-banner.md) — Explaining a problem in detail.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/status-dot)
