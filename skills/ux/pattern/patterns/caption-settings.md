# Caption Settings · 자막 설정

- Slug: `caption-settings` · Kind: component · Category: `media` (Media playback)
- Summary: Turn captions on and pick their language and text size.
- Summary (ko): 자막을 켜고 언어와 글자 크기를 고르는 설정

Settings that turn a video's captions on and off and pick their language and text size. Each change shows at once in the caption over the video.

## When to use

- Letting people turn captions on and off for videos with speech.
- Offering captions in several languages.
- Letting people pick a text size that reads on small screens or from a distance.

## When not to use

- Videos with no speech (use descriptive text instead).
- Videos with captions burned into the picture (say so instead).
- Captions are the only setting (a single CC toggle button is enough).

## Accessibility

- The captions switch uses role="switch" and aria-checked to give its state.
- With captions off, language and size stay visible but disabled.
- Give the caption a dark backing so it reaches 4.5:1 contrast over the video.

## Alternatives

- [Toggle Button](toggle-button.md) — Only turning captions on and off.
- [Playback Speed](playback-speed.md) — Sitting in the same player settings menu.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/caption-settings)
