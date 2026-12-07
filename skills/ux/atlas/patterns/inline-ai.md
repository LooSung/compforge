# Inline AI · 인라인 AI 호출

- Slug: `inline-ai` · Kind: component · Category: `ai` (AI screens)
- Summary: Invoking AI commands right inside an editor without leaving the text.
- Summary (ko): 에디터 안에서 흐름을 끊지 않고 바로 AI 명령을 호출해 문장을 다듬는 패턴

Inline AI lets users trigger commands like polish or summarize directly inside a writing surface, previewing the suggestion in place before applying or canceling it.

## When to use

- Polishing, shortening, or rewriting text right inside a document, email, or note without opening a separate chat.
- Passing the current cursor or selection context to AI via a slash command or inline trigger.
- Letting users preview a suggestion and choose Apply or Cancel before replacing their text.

## When not to use

- Multi-turn exploratory conversations that need persistent back-and-forth history.
- Complex tasks spanning multiple documents or external files.
- Read-only screens without text authoring.

## Accessibility

- Set aria-expanded on the trigger button to expose whether the inline menu is open.
- Support full keyboard navigation across command items and closing via Cancel.
- Preview AI output before replacing user text so changes remain intentional and reversible.

## Alternatives

- [Command Palette](command-palette.md) — Running app-wide commands rather than editing local text.
- [Canvas Split View](canvas-split-view.md) — Keeping a full chat thread next to a longer draft.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/inline-ai)
