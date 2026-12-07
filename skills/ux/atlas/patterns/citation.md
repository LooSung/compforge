# Citation · 출처 표시

- Slug: `citation` · Kind: component · Category: `ai` (AI screens)
- Summary: Links to the sources behind an answer.
- Summary (ko): 답변 근거 링크

Citations put numbers after sentences in an answer and show the source title, site, and a link to the original when pressed. The numbers match the source list under the answer, so either side leads to the evidence.

## When to use

- AI that answers from searched material.
- Topics where fact-checking matters.
- Answers that mix several sources.

## When not to use

- Creative writing or summaries without sources.
- So many numbers that they break up the sentences.
- Only internal material whose links can't be opened.

## Accessibility

- Number buttons are read with names such as Source 1: title.
- The card connects with aria-expanded and aria-controls and closes with Esc.
- The source list is an ol, conveying the numbers and order.
- External links open in a new tab.

## Alternatives

- [Tooltip](tooltip.md) — Showing a short explanation.
- [Popover](popover.md) — A small card opened by pressing.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/citation)
