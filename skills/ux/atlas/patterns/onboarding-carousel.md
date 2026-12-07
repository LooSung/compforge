# Onboarding Carousel · 온보딩 슬라이드

- Slug: `onboarding-carousel` · Kind: component · Category: `onboarding` (First run)
- Summary: A service introduction to swipe through.
- Summary (ko): 넘기며 보는 서비스 소개
- Compare: [Onboarding / Coach Mark](../comparisons/onboarding-coach-mark.md)

An onboarding carousel introduces the core of a service in three or four screens, one at a time, to people opening the app for the first time. Skip is always visible, it never advances on its own, and the last screen's button becomes Get started.

## When to use

- Services that must introduce unfamiliar concepts up front.
- There are about three key points to introduce.
- You show what people get before they sign up.

## When not to use

- Simple apps people can use just by looking (let them start right away).
- Long content like a feature manual.
- You'd block skipping.

## Accessibility

- Skip, the dots, and Next are all real buttons, usable with the keyboard.
- The arrow keys also move between screens.
- The title is read via aria-live when it changes.
- Dot buttons are named for which introduction they are, and the current dot is marked with aria-current.

## Alternatives

- [Coach Mark](coach-mark.md) — Pointing at one button on the real screen.
- [Welcome Screen / Modal](welcome-screen.md) — Just a greeting on one screen.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/onboarding-carousel)
