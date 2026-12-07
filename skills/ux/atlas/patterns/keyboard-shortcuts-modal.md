# Keyboard Shortcuts Modal · 단축키 안내 모달

- Slug: `keyboard-shortcuts-modal` · Kind: component · Category: `overlay` (Overlays)
- Summary: A quick reference dialog listing keyboard shortcuts opened with ?.
- Summary (ko): ? 키나 버튼으로 앱의 키보드 단축키 목록을 한눈에 보여 주는 안내 모달

Keyboard shortcuts modal groups key chords with semantic &lt;kbd> tags in one scannable sheet so power users can check shortcuts and press Escape to return straight to their work.

## When to use

- Productivity apps, mail clients, and issue trackers with a rich set of keyboard shortcuts.
- Letting users press ? or click a help button to glance at shortcuts without leaving their current view.
- Presenting OS-appropriate modifier keys (⌘ on macOS, Ctrl on Windows) in one scannable sheet.

## When not to use

- Apps with only one or two shortcuts that fit right inside button tooltips.
- Touch-only mobile experiences where physical keyboards are rarely used.

## Accessibility

- Use role="dialog", aria-modal="true", and aria-label, and close on Escape.
- Pair descriptions and key chords with &lt;dl> and semantic &lt;kbd> tags.
- Do not hijack the ? key while keyboard focus is inside a text input or textarea.

## Alternatives

- [Command Palette](command-palette.md) — Searching and running commands immediately rather than only reading shortcuts.
- [Modal Dialog](modal-dialog.md) — General-purpose modal content or forms.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/keyboard-shortcuts-modal)
