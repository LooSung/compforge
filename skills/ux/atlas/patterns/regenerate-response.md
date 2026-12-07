# Regenerate Response · 답변 다시 생성

- Slug: `regenerate-response` · Kind: component · Category: `ai` (AI screens)
- Summary: Generating a new answer and comparing it with the previous one.
- Summary (ko): 새 답변을 만들고 이전 답변과 비교

Regenerate response creates a new answer to the same question without discarding the previous one, and people move between them with ‹ 1 / 2 ›. Since the earlier answer they liked isn't lost, they can try again freely.

## When to use

- Questions with several possible answers, such as naming or writing copy.
- Letting people try again when they don't like an answer.
- Versions need comparing.

## When not to use

- Encouraging different answers to factual questions.
- Too many versions pile up (keep only the latest few).
- The question itself needs changing (use edit prompt).

## Accessibility

- The previous and next answer buttons have names and turn off at the ends.
- Which answer is showing is written out.
- The answer area announces the changed answer with aria-live.
- The button is disabled while generating.

## Alternatives

- [Edit Prompt](edit-prompt.md) — Asking again with a changed question.
- [Response Feedback](response-feedback.md) — Putting the regenerate button in the tool row.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/regenerate-response)
