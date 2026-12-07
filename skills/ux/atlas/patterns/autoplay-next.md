# Autoplay Next · 다음 동영상 자동 재생

- Slug: `autoplay-next` · Kind: component · Category: `media` (Media playback)
- Summary: Play the next video after a few seconds, with a way to cancel.
- Summary (ko): 영상이 끝나면 몇 초 뒤 다음 영상을 재생하고 취소할 수 있게

When a video ends, the next one is shown and plays after a short countdown. Cancel and Play now are the same size, and autoplay can be turned off in the settings.

## When to use

- When what to watch next is clear, as in a series or playlist.
- Showing what to do next right after a video ends.
- Carrying on after a few seconds, while stopping stays one tap away.

## When not to use

- The next video is unrelated to this one (show a list of suggestions).
- Services, such as for children, that must avoid endless watching.
- There is no setting to turn autoplay off.

## Accessibility

- The countdown is visual only and not read every second.
- Make Cancel as large and as close as the play button.
- Let people turn autoplay off right on the same screen.

## Alternatives

- [Infinite Scroll](infinite-scroll.md) — Loading more items to browse.
- [Video Controls](video-controls.md) — Playing a single video.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/autoplay-next)
