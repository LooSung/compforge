# Edit Prompt · 고쳐 묻기

- Slug: `edit-prompt` · Kind: component · Category: `ai` (AI screens)
- Summary: Fixing a sent question and asking again from that point.
- Summary (ko): 보낸 질문을 고쳐 그 지점부터 다시 묻기

Edit prompt lets people fix a question they already sent, in place. Pressing edit turns the bubble into an input; sending answers again from that question onward, and a line says so.

## When to use

- People want to ask again with the question slightly changed.
- Fixing a typo or a missing condition.
- Changing an earlier part of the conversation to go in another direction.

## When not to use

- Keeping the question and only getting a new answer (use regenerate response).
- Messages written by other people.
- Work conversations where edit history must be kept.

## Accessibility

- Pressing edit moves focus to the input with the original text selected.
- Cancel or Esc returns to the original state and the edit button.
- That it answered again is announced with role=status.
- The input is named Edit question.

## Alternatives

- [Regenerate Response](regenerate-response.md) — Getting a new answer to the same question.
- [Chat Interface](chat-interface.md) — The whole conversation where questions and answers pile up.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/edit-prompt)
