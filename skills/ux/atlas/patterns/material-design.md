# Material Design · 머티리얼

- Slug: `material-design` · Kind: concept · Category: `design-style` (Design styles)
- Summary: Layers of paper and shadows.
- Summary (ko): 종이 층과 그림자

Material Design treats screen elements as sheets of paper at different heights and uses shadow size to show which is above which. A pressed button grows its shadow as if lifting slightly, and buttons use uppercase letters with wide spacing.

## Origin

The design system Google announced at Google I/O in June 2014. It was named for the idea that screen elements have layers and shadows like real materials such as paper and ink, and it continued as Material You (Material 3) in 2021.

## When to use

- Screens where hierarchy matters, such as stacked cards or floating buttons.
- Giving an experience close to Android apps.
- Showing the pressed state through a change in shadow.

## When not to use

- Shadows on every element would blur the hierarchy.
- You'd apply the uppercase rule as is to Korean buttons.
- Services where a unique brand impression matters more.

## Accessibility

- Announce the pressed state with color and words, not shadow alone.
- Convey the play state with aria-pressed.
- Keep text-to-background contrast at 4.5:1 or more.
- Keep shadow changes short to reduce motion load.

## Alternatives

- [Flat Design](flat-design.md) — Planes only, without shadows.
- [Neumorphism](neumorphism.md) — Soft bulges and dents.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/material-design)
