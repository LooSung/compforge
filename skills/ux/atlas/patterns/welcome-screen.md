# Welcome Screen / Modal · 환영 화면

- Slug: `welcome-screen` · Kind: component · Category: `onboarding` (First run)
- Summary: A first-visit greeting and a start button.
- Summary (ko): 첫 방문 인사와 시작 버튼

A welcome modal greets first-time visitors with one sentence about what the service does and a start button. People can choose to look around first, and closing it with Esc counts as looking around.

## When to use

- The first screen right after sign-up or on a first visit.
- A single start button can decide the next action.
- It can be shown just once.

## When not to use

- You'd show it again on every visit.
- There are several screens to introduce (use an onboarding carousel).
- You'd slip in ads or promotions.

## Accessibility

- Open the native dialog element with showModal so focus stays inside.
- On open, focus goes to the Get started button.
- Closing with Esc counts as Look around first.
- Connect the title with aria-labelledby.

## Alternatives

- [Onboarding Carousel](onboarding-carousel.md) — Introducing across several screens.
- [Modal Dialog](modal-dialog.md) — An ordinary confirmation window.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/welcome-screen)
