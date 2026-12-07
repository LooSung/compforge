# Bottom Tab Bar · 하단 탭 바

- Slug: `bottom-tab-bar` · Kind: component · Category: `navigation` (Navigation)
- Summary: Switching between the main screens on mobile.
- Summary (ko): 모바일 주요 화면 전환
- Compare: [Top Bar / Bottom Tab Bar](../comparisons/top-bar-bottom-tab-bar.md)

A bottom tab bar lines up three to five main screens with icons and names at the bottom of a mobile screen. It sits within thumb reach, so people can move between screens with one hand.

## When to use

- A mobile app has three to five top-level screens.
- People move between those screens often.
- You need to show counts of new items too.

## When not to use

- There are six or more screens (put the rest under More).
- On desktop screens (use top navigation or a sidebar).
- You're switching views within one screen (use tabs or a segmented control).

## Accessibility

- Always show a name under each icon.
- The current screen has aria-current="page" and is marked with both color and weight.
- Put the badge number in the aria-label, such as "3 new notifications", so it's read out.
- Add safe-area padding to clear the home indicator.

## Alternatives

- [Tabs](tabs.md) — Switching views within one screen.
- [Mobile Menu](mobile-menu.md) — When there are many menu items.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/bottom-tab-bar)
