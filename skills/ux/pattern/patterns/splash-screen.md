# Splash Screen · 스플래시 화면

- Slug: `splash-screen` · Kind: component · Category: `onboarding` (First run)
- Summary: The screen shown while an app gets ready.
- Summary (ko): 앱 시작 직후 준비하는 동안 보이는 화면

A splash screen shows the logo while the app opens and moves straight to home when it's ready. It stays a minimum time so it doesn't flash, but never holds people once everything is ready.

## When to use

- Data must be prepared when the app first opens.
- The brand can be shown briefly.
- Preparation takes around a second.

## When not to use

- You'd keep showing it like an ad after everything is ready.
- Every web page transition (use a skeleton).
- Long tasks (show progress).

## Accessibility

- While preparing, announce it to screen readers with aria-busy and role=status.
- The logo and spinner are decorative, so they're aria-hidden.
- With reduced motion, the spin and fade stop.
- A minimum display time of 600ms prevents flicker.

## Alternatives

- [Skeleton](skeleton.md) — Showing the screen's shape first.
- [Spinner](spinner.md) — Waiting on only part of the screen.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/splash-screen)
