# Blackletter · 블랙레터

- Slug: `blackletter` · Kind: concept · Category: `typography-style` (Type styles)
- Summary: A typeface with angular, ornamented strokes.
- Summary (ko): 각진 획과 장식이 들어간 서체

Blackletter is the angular, ornamental type of medieval European manuscripts. Hangul has no such form, so it's used with Latin text; this example uses Unicode mathematical Fraktur characters with a separate name for screen readers.

## Origin

The bold, angular letters of medieval European manuscripts, called blackletter because the strokes are so dense the page looks black. The Gutenberg Bible of the 1450s was printed in it.

## When to use

- Classic logos such as tradition, beer, or newspaper mastheads.
- Music (metal) album covers.
- One or two words of Latin text.

## When not to use

- Body text or Korean sentences.
- Using Unicode decorative characters as real text (problems with search and screen reading).
- Small sizes.

## Accessibility

- Screen readers read Unicode decorative characters one by one, so add role=img and an aria-label (Weekend Market).
- Write the Korean phrase alongside to convey the meaning.
- Don't use decorative characters for text that must be searched or copied.
- A toggle to compare with plain text shows the difference the effect makes.

## Alternatives

- [Art Deco](art-deco.md) — A decorative classic mood.
- [Editorial Typography](editorial-typography.md) — Serif headings.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/blackletter)
