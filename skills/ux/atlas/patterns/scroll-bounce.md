# Scroll Bounce · 스크롤 바운스백

- Slug: `scroll-bounce` · Kind: component · Category: `gesture` (Gestures)
- Summary: Scrolling that stretches at the end and springs back.
- Summary (ko): 끝에서 늘어났다 돌아오는 스크롤

Scroll bounce stretches a list by a third of the finger's distance when people pull past its start or end, and springs back on release. It lets people feel that there's no more content and keeps the page behind from scrolling.

## When to use

- You mark the end of a scroll area that looks like a mobile app.
- Scrolling inside a modal or panel shouldn't leak to the page.
- Used together with pull to refresh.

## When not to use

- iOS default scrolling, where the browser already bounces.
- Whole pages of long documents.
- People who turned on reduced motion.

## Accessibility

- overscroll-behavior: contain prevents scroll chaining.
- The scroll area has a tabIndex and a name, so it can be scrolled with the keyboard.
- The stretch is decorative and isn't used to convey information.
- The bounce animation turns off with reduced motion.

## Alternatives

- [Pull to Refresh](pull-to-refresh.md) — Pulling at the end to load new content.
- [Momentum Scrolling](momentum-scrolling.md) — Scrolling that continues after release.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/scroll-bounce)
