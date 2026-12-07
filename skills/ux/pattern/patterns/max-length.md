# Max Length · 입력 제한

- Slug: `max-length` · Kind: component · Category: `text-input` (Text input)
- Summary: Input that stops at the limit.
- Summary (ko): 한도에 닿으면 입력을 멈춤
- Compare: [Character Counter / Max Length](../comparisons/character-counter-max-length.md)

A max length stops input once a set number of characters is typed. The limit is written beforehand and reaching it is announced, so people know why nothing more goes in.

## When to use

- Values of a set length, like nicknames and postal codes.
- Extra characters cannot be stored.
- Short values that are unlikely to be cut off.

## When not to use

- Reviews that can be trimmed afterwards (use a character counter).
- Pasted text must not be cut without notice.
- Blocking without saying the limit.

## Accessibility

- The limit is written before typing and linked with aria-describedby (WCAG 3.3.2).
- Reaching the limit is announced with role="status".
- The server checks the same length.

## Alternatives

- [Character Counter](character-counter.md) — Allowing text past the limit.
- [Input Mask](input-mask.md) — Fitting text to a set format.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/max-length)
