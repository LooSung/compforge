# Suggested Prompts · 추천 질문

- Slug: `suggested-prompts` · Kind: component · Category: `ai` (AI screens)
- Summary: Examples you press to ask right away.
- Summary (ko): 눌러서 바로 묻는 예시

Suggested prompts show a few example questions about what the assistant does well while the conversation is empty. Pressing one sends it at once, so people who don't know what to ask can learn by trying.

## When to use

- The empty screen of a new conversation.
- The assistant's strengths are well defined.
- Many people are using it for the first time.

## When not to use

- Always showing them while a conversation is underway.
- Disguising ads or sales as questions.
- So many examples that choosing gets hard.

## Accessibility

- The examples are real buttons, chosen with the keyboard.
- The group is named Suggested questions.
- The question text becomes the button name.
- Pressing one announces the result with role=status.

## Alternatives

- [Empty State](empty-state.md) — An empty state that suggests the next action.
- [Prompt Input](prompt-input.md) — Letting people write their own question.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/suggested-prompts)
