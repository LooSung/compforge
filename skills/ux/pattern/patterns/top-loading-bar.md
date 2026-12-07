# Top Loading Bar · 상단 로딩 바

- Slug: `top-loading-bar` · Kind: component · Category: `loading` (Loading)
- Summary: A thin bar at the top that shows loading between pages.
- Summary (ko): 페이지를 이동할 때 화면 상단의 가는 막대로 로딩 상태 표시

A top loading bar fills a thin bar at the very top while a page or screen loads. The current screen stays in place, so nothing flickers, and quick transitions never show it at all.

## When to use

- A single-page app is loading data for the next screen.
- People wait without the current screen being cleared.
- Most transitions finish within one or two seconds.

## When not to use

- Only part of the screen reloads (use a skeleton or spinner).
- Progress is known exactly (use a progress bar).
- Tasks taking more than a few seconds (use a progress toast).

## Accessibility

- The bar is a named progressbar, and aria-hidden when not visible.
- Put aria-busy on the loading area to say it's changing.
- It appears only after a short delay, so fast transitions don't flicker.
- Motion uses only transform, and transitions turn off with reduced motion.

## Alternatives

- [Skeleton](skeleton.md) — Drawing the new screen's space first.
- [Delayed Spinner](delayed-spinner.md) — Waiting within an area.
- [Progress Bar](progress-bar.md) — When progress is known.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/top-loading-bar)
