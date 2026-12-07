# Delayed Spinner · 지연 표시 로더

- Slug: `delayed-spinner` · Kind: component · Category: `loading` (Loading)
- Summary: A loader that doesn't appear for short waits at all.
- Summary (ko): 짧은 대기에는 아예 안 뜨는 로더

A delayed spinner appears only when a wait passes a set time. Fast requests don't flash a spinner, and once one appears it stays for a minimum time so it doesn't flicker.

## When to use

- Requests that are usually fast but sometimes slow.
- A spinner flashing on and off is distracting.
- Frequently repeated loading, such as switching filters or tabs.

## When not to use

- Tasks that always take long (show progress from the start).
- Places where no immediate reaction makes people press again (change the button state right away).
- Lists whose layout should be reserved in advance (use a skeleton).

## Accessibility

- The spinner is read only when it appears, with role="status" and a "Loading" message.
- Short requests announce nothing, so screen reader users don't hear needless messages either.
- A minimum display time prevents a rapidly flickering screen.
- The rotation stops with reduced motion.

## Alternatives

- [Spinner](spinner.md) — The wait is always long enough to notice.
- [Skeleton](skeleton.md) — Showing the space for incoming content first.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/delayed-spinner)
