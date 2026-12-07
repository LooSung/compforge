# Response Feedback · 답변 평가

- Slug: `response-feedback` · Kind: component · Category: `ai` (AI screens)
- Summary: Copy, like, dislike, and regenerate.
- Summary (ko): 복사·좋아요·싫어요·다시 생성

Response feedback is a row of icons under an answer: copy, good answer, poor answer, and regenerate. Good and poor are mutually exclusive toggles, so pressing one again undoes it.

## When to use

- Under every AI answer.
- You collect answer quality to improve it.
- Answers are often moved elsewhere.

## When not to use

- Messages written by people (use emoji reactions).
- So many tools that the row overflows (group them under More).
- Popups that force a rating.

## Accessibility

- Each icon button has a name and a title.
- Good and poor are aria-pressed toggles.
- The copy result is announced in a hidden role=status.
- The group is named Answer tools.

## Alternatives

- [Thumbs Feedback](thumbs-feedback.md) — Asking at the end of an article whether it helped.
- [Regenerate Response](regenerate-response.md) — Comparing a new answer with the previous one.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/response-feedback)
