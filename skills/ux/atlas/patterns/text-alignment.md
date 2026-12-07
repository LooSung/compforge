# Text Alignment · 글자 정렬

- Slug: `text-alignment` · Kind: concept · Category: `foundations` (Design foundations)
- Summary: How lines of text line up at their edges.
- Summary (ko): 여러 줄 글의 시작과 끝을 맞추는 방법

Text alignment decides how lines of text line up. Left alignment makes the next line easy to find, centring suits short text, and justifying opens gaps between words in narrow boxes.

## When to use

- Left alignment for body text of several lines.
- Centring for headings of two lines or fewer and empty screens.
- Right alignment for columns of numbers.

## When not to use

- Centring long body text.
- Justifying in a narrow box.
- Mixing alignments within one group.

## Accessibility

- Body text is not justified (WCAG 1.4.8).
- Using start in place of left also fits right-to-left languages.

## Alternatives

- [Line Breaking](line-break.md) — Deciding where lines break.
- [Container Width](container-width.md) — Setting the length of lines.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/text-alignment)
