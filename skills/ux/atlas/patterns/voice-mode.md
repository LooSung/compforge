# Voice Mode · 음성 대화 모드

- Slug: `voice-mode` · Kind: component · Category: `ai` (AI screens)
- Summary: Hands-free AI voice conversation with live state and captions.
- Summary (ko): 듣기·생각·말하기 상태와 실시간 자막으로 AI와 음성 대화를 이어 가는 화면

Voice mode focuses the interface on spoken interaction, clearly separating listening, thinking, and speaking states with waveform visuals, live captions, and a prominent stop control.

## When to use

- Hands-free situations such as walking, cooking, or commuting where speaking is faster than typing.
- Real-time spoken workflows like language practice or voice brainstorming.
- Interfaces that must clearly distinguish listening, thinking, and speaking states with live captions.

## When not to use

- Tasks centered on tables, code, or dense documents that require scanning and copying.
- Quiet offices or public settings where voice input and audio playback are impractical.
- Audio-only experiences that omit captions for deaf or hard-of-hearing users.

## Accessibility

- Communicate listening, thinking, and speaking via role="status" text in addition to waveform visuals.
- Display live transcripts and captions alongside spoken audio for accessibility in noisy or silent environments.
- Provide a prominent Stop button to interrupt at any moment and reduce waveform motion under prefers-reduced-motion.

## Alternatives

- [Chat Interface](chat-interface.md) — Text input and scrollable message history are the main workflow.
- [Thinking Indicator](thinking-indicator.md) — Showing a wait state inside a text conversation.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/voice-mode)
