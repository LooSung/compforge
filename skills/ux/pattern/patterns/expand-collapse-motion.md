# Expand/Collapse Motion · 펼침 동작

- Slug: `expand-collapse-motion` · Kind: component · Category: `motion` (Transitions and motion)
- Summary: A card that grows in place to reveal more.
- Summary (ko): 카드가 제자리에서 커지며 내용을 펼침

Expand/collapse motion grows a folded card downward in place to show its details when pressed. Changing grid-template-rows from 0fr to 1fr opens it to the real content height without measuring it.

## When to use

- Cards with details below a summary, such as orders or notifications.
- Showing more within a list without changing screens.
- The expanded content differs in height from item to item.

## When not to use

- The details are long enough to cover the screen (move to a detail screen).
- Several must be compared at once (use a table).
- The surrounding layout shakes a lot while expanding.

## Accessibility

- Put aria-expanded and aria-controls on the button to announce the expanded state.
- Folded content is inert, so it's skipped by Tab and screen readers.
- The expand arrow is decorative, so it's aria-hidden.
- With reduced motion, height changes apply instantly.

## Alternatives

- [Accordion](accordion.md) — Folding and unfolding several sections.
- [Page Transition](page-transition.md) — The content is long enough to need a new screen.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/expand-collapse-motion)
