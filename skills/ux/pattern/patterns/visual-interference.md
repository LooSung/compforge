# Visual Interference · 시각적 간섭

- Slug: `visual-interference` · Kind: concept · Category: `dark-patterns` (Dark patterns)
- Summary: Hiding the way to decline, or key terms, in faint small print.
- Summary (ko): 거절이나 중요한 조건을 흐리고 작게 숨기기

A dark pattern that makes the wanted choice big and bright and the way to decline, or an unfavourable term, faint and small so it's easy to miss. The fair way is to highlight a recommendation if you like but keep the other choice clearly visible as a button of the same shape.

## Origin

Colin Gray and colleagues grouped it as "interface interference" when they sorted dark patterns into five kinds in their 2018 CHI paper "The Dark (Patterns) Side of UX Design". A faded decline button is the classic example.

## When to use

- Balancing buttons on upsell, permission or consent screens.
- Checking the contrast and size of decline links.
- Reviewing how ads are told apart from content.

## When not to use

- Making the decline button nearly the colour of the background.
- Hiding important terms in small, faint text.

## Accessibility

- Keep text contrast of at least 4.5:1 on decline buttons too (WCAG 1.4.3).
- Give everything clickable a button shape and at least 24px of size (WCAG 2.5.8).

## Alternatives

- [Confirmshaming](confirmshaming.md) — Wording that guilt-trips people for declining.
- [Disguised Ads](disguised-ads.md) — Ads made to look like content.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/visual-interference)
