# Interactive Transcript · 재생 연동 스크립트

- Slug: `interactive-transcript` · Kind: component · Category: `navigation` (Navigation)
- Summary: Highlighting the sentence being played and seeking to any sentence.
- Summary (ko): 재생 중인 문장을 강조하고 문장을 눌러 그 시점으로 이동

An interactive transcript lists a recording's script with timestamps and highlights the sentence being played. Pressing a sentence seeks there; when people scroll the transcript themselves, following pauses so they keep their place.

## When to use

- The media is speech-heavy, such as lectures, interviews or meeting recordings.
- People skim the text for a passage and want to listen from that point.
- Captions need to be readable at length outside the video.

## When not to use

- The media is music or a short clip with little speech.
- There is no script and automatic captions are poor enough to confuse.
- The screen is too narrow for both video and transcript (offer captions instead).

## Accessibility

- Make each sentence a button with its time and text, and mark the one being played with aria-current.
- When people scroll the transcript by wheel, touch or keyboard, stop following and offer a "Back to current" button.
- Keep automatic scrolling inside the transcript box; never scroll the whole page.
- Switch the play button's name between "Play" and "Pause" with its state.

## Alternatives

- [Table of Contents](table-of-contents.md) — Showing and moving to positions in a written document.
- [Scroll Progress](scroll-progress.md) — Showing only how much has been read.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/interactive-transcript)
