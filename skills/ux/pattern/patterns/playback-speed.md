# Playback Speed · 재생 속도

- Slug: `playback-speed` · Kind: component · Category: `media` (Media playback)
- Summary: A menu to pick a playback speed from 0.5× to 2×.
- Summary (ko): 0.5배부터 2배까지 재생 속도를 고르는 메뉴

A menu that picks a playback speed from 0.5× to 2×. The current speed is checked, and changing it updates the time left as well.

## When to use

- Talk-heavy content such as lectures and podcasts that people speed up or slow down.
- Slowing down a follow-along video to see the moves.
- Showing how the time left changes with the speed.

## When not to use

- Content whose meaning breaks at another speed, such as music or live streams.
- Videos only a few seconds long.
- A separate menu when there are many other settings (put it inside the settings menu).

## Accessibility

- Give the menu button aria-haspopup="menu" and aria-expanded.
- Make the speeds menuitemradio items with aria-checked on the current one.
- Arrow keys move through them, and Escape or a choice returns focus to the menu button.

## Alternatives

- [Radio Group](radio-group.md) — Only three or four speeds, always shown.
- [Video Controls](video-controls.md) — The playback bar to hold the speed button.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/playback-speed)
