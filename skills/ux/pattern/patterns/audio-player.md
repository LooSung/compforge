# Audio Player · 오디오 플레이어

- Slug: `audio-player` · Kind: component · Category: `media` (Media playback)
- Summary: Resume and skip through spoken audio such as podcasts.
- Summary (ko): 팟캐스트처럼 말로 된 소리를 이어 듣고 건너뛰는 플레이어

A player for long audio such as podcasts or lectures. It resumes where people stopped, and the back 15 seconds and forward 30 seconds buttons replay or skip ahead.

## When to use

- Playing long spoken audio such as podcasts, recorded lectures and audiobooks.
- Letting people pick up where they stopped.
- People often replay a sentence or skip an ad.

## When not to use

- Content with video (use video controls).
- Short sound effects or voice messages (one play button is enough).
- Music apps that move through many tracks (they need a playlist and next track button).

## Accessibility

- Skip buttons read both the number and the direction, such as "Back 15 seconds".
- Give the position range input an aria-valuetext with the current time and full length.
- Group the whole player in a region named after the episode title.

## Alternatives

- [Video Controls](video-controls.md) — Playing along with a video.
- [Mini Player](mini-player.md) — Listening on while moving to other screens.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/audio-player)
