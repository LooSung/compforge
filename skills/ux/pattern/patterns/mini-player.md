# Mini Player · 미니 플레이어

- Slug: `mini-player` · Kind: component · Category: `media` (Media playback)
- Summary: Keep playing in a small corner player once the full one scrolls away.
- Summary (ko): 플레이어가 화면 밖으로 나가면 구석에 작게 붙어 재생을 이어 감

When the player scrolls off screen, a small player docks in the corner and playback carries on. Tapping it goes back to the full player, and closing it stops playback.

## When to use

- Letting people keep watching while they read the comments or description below.
- Not cutting playback while people browse a list.
- Music or podcasts that must carry on across screens.

## When not to use

- Screens with one short video (nothing to scroll).
- It would cover too much of the content on small screens.
- Ad videos that follow people around making sound.

## Accessibility

- The mini player is a section named after the video's title.
- Give expand, play and close their own readable names.
- It does not steal focus when it appears, and closing it stops playback.

## Alternatives

- [Video Controls](video-controls.md) — Handling playback in place.
- [Audio Player](audio-player.md) — Listening on to sound only.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/mini-player)
