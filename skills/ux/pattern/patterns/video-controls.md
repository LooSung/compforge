# Video Controls · 동영상 컨트롤

- Slug: `video-controls` · Kind: component · Category: `media` (Media playback)
- Summary: The bar under a video for play, position, sound and full screen.
- Summary (ko): 재생, 위치, 소리, 전체 화면을 다루는 동영상 아래 막대

A control bar laid over a video. Play and pause, the position and time, mute and full screen sit on one line, and shortcuts work too.

## When to use

- Adding play, position and sound controls to a custom video player.
- The browser's own controls cannot match the service's look or features.
- Keeping shortcuts and screen reader support in one place.

## When not to use

- Simple videos where the built-in controls are enough (use &lt;video controls>).
- Silent looping background video (one pause button instead of controls).
- Audio-only content (use an audio player).

## Accessibility

- Name the play button after what pressing it does now (play or pause).
- The position is a native range input moved with the arrow keys, and aria-valuetext reads the time.
- Single-letter shortcuts such as K and M work only while focus is in the controls.

## Alternatives

- [Audio Player](audio-player.md) — Playing sound only.
- [Seek Preview](seek-preview.md) — Helping people find a scene in a long video.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/video-controls)
