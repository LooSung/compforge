# Meatballs ⋯ · 미트볼

- Slug: `meatballs` · Kind: concept · Category: `icon-names` (Icon names)
- Summary: Three horizontal dots for more.
- Summary (ko): 가로 점 세 개, 더보기
- Compare: [Kebab / Meatballs](../comparisons/kebab-meatballs.md)

The meatballs icon is three dots in a row, named for looking like meatballs on a plate. It sits in a corner of a post or card and opens extra actions such as copy link and report.

## When to use

- Extra actions in the header of a post or card.
- Showing more on iOS or the web.
- Spots with more horizontal than vertical room.

## When not to use

- You'd hide main actions.
- You'd mix it with three vertical dots.
- Spots where it could be confused with an ellipsis (…) for truncated text.

## Accessibility

- Give the icon button a name such as More for post.
- Add aria-haspopup=menu and aria-expanded.
- Announce the result with role=status.
- The three dots are decorative, so they're aria-hidden.

## Alternatives

- [Kebab ⋮](kebab.md) — More, as three vertical dots.
- [Long Press](long-press.md) — Opening extra actions with a gesture.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/meatballs)
