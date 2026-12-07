# Progress Ring · 원형 진행률

- Slug: `progress-ring` · Kind: component · Category: `loading` (Loading)
- Summary: Progress when space is tight.
- Summary (ko): 공간이 좁을 때의 진행률

A progress ring shows progress around the edge of a circle. On a card corner or over a thumbnail, where a bar won't fit, it still shows at a glance how far along something is.

## When to use

- Places with little horizontal room, such as cards, icons, or thumbnails.
- Tasks whose progress is known exactly, such as backups or syncing.
- You show the progress of several items side by side.

## When not to use

- The progress can't be known (use a spinner).
- Precise comparison is needed in a wide area (a progress bar is easier to read).
- Figures that aren't progress, such as achievement against a goal (use a donut chart).

## Accessibility

- Announce the current value with role="progressbar" and aria-valuenow, and say what's in progress with aria-label.
- The percentage in the middle repeats the value, so it's aria-hidden.
- Show "Backup complete" in words so completion isn't conveyed only by the green color.
- Changes in arc length happen without a transition under reduced motion.

## Alternatives

- [Progress Bar](progress-bar.md) — There's enough horizontal room.
- [Spinner](spinner.md) — How much is left can't be known.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/progress-ring)
