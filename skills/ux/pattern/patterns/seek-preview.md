# Seek Preview · 탐색 미리보기

- Slug: `seek-preview` · Kind: component · Category: `media` (Media playback)
- Summary: Preview the scene and chapter before jumping on the timeline.
- Summary (ko): 재생 위치 막대 위에서 건너뛸 장면과 챕터를 미리 보여 줌

Hovering over or dragging along the timeline shows that point's frame, chapter name and time in a bubble. People see where they will land before they click.

## When to use

- Long videos such as lectures and cooking videos, where people often skip to a scene.
- Showing which chapter or step the video is in.
- Cutting wasted clicks by showing the destination first.

## When not to use

- Short videos of about a minute (a plain timeline is enough).
- Live streams with no preview frames to show.
- Relying on hover alone on touch screens (it must show while dragging too).

## Accessibility

- The preview bubble is decorative and hidden; the range input's aria-valuetext carries the time and chapter.
- Focusing with the keyboard shows the preview for the current position.
- Chapter breaks are gaps, not colours, so they show in greyscale too.

## Alternatives

- [Video Controls](video-controls.md) — The basic timeline for short videos.
- [Table of Contents](table-of-contents.md) — Listing the chapters to choose from.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/seek-preview)
