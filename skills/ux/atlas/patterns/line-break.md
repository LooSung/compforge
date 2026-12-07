# Line Breaking · 줄바꿈

- Slug: `line-break` · Kind: concept · Category: `foundations` (Design foundations)
- Summary: Where long text moves to the next line.
- Summary (ko): 긴 글이 다음 줄로 넘어가는 자리

Line breaking decides where long text moves to the next line. Korean broken between letters splits words in two, so break at words, and even out line lengths in headings for a neater look.

## When to use

- Korean headings and notices.
- Narrow cards and phone screens.
- Evening out headings of two or three lines.

## When not to use

- Text without spaces, like long addresses or code.
- Fixing the breaks by hand.
- Balancing long body text.

## Accessibility

- Lines move when text is enlarged, so do not fix them with br.
- Long words cause no sideways scrolling at 320px wide (WCAG 1.4.10).

## Alternatives

- [Text Alignment](text-alignment.md) — Lining up the edges of lines.
- [Read More](read-more.md) — Folding long text away.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/line-break)
