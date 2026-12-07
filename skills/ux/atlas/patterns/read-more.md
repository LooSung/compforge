# Read More · 더 보기 접기

- Slug: `read-more` · Kind: component · Category: `disclosure` (Disclosure)
- Summary: Shortened text that expands.
- Summary (ko): 긴 글을 줄였다가 펼치기
- Compare: [Accordion / Read More](../comparisons/accordion-read-more.md)

Read more shows a few lines of a long description and expands the full text in place when people press it. Lists and cards stay short, and anyone who wants to can read to the end.

## When to use

- Texts of varying length, such as property introductions, product descriptions, or reviews.
- Heights need to line up in cards or lists.
- Reading the beginning is enough for most people.

## When not to use

- Terms or warnings that must be read (show them in full from the start).
- Texts of only a few lines.
- A long answer under a single title (use a disclosure or an accordion).

## Accessibility

- The button appears only when the text actually overflows, and connects to it with aria-expanded and aria-controls.
- The button comes right after the text, so focus continues from the same place after expanding.
- The shortened text is all in the DOM, so screen readers can read the whole thing.
- When the screen size changes, measure again to show or hide the button.

## Alternatives

- [Disclosure](disclosure.md) — Opening content by pressing a title.
- [Accordion](accordion.md) — Folding several questions and answers.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/read-more)
