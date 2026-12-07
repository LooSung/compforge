# Coach Mark · 코치마크

- Slug: `coach-mark` · Kind: component · Category: `onboarding` (First run)
- Summary: A one-time hint pointing at a button.
- Summary (ko): 버튼을 가리키는 한 번짜리 안내
- Compare: [Onboarding / Coach Mark](../comparisons/onboarding-coach-mark.md)

A coach mark dims the rest of the screen, lights up one button, and explains its use in a short bubble. It shows only the first time and disappears once acknowledged.

## When to use

- Key buttons that are easy to miss at first, such as new note or share.
- Buttons that moved in an update.
- Once per screen, for one thing only.

## When not to use

- Explaining several buttons in turn (use a product tour).
- The button name alone is clear enough.
- You'd show it again on every visit.

## Accessibility

- The bubble is role=dialog, named by its text.
- On open, focus goes to the OK button, and Esc closes it.
- The dimmed area is decorative, so it's aria-hidden, and the highlighted button can still be pressed.
- Keep the bubble's text to one short sentence.

## Alternatives

- [Product Tour](product-tour.md) — Pointing at several places in order.
- [Tooltip](tooltip.md) — A short explanation only on hover.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/coach-mark)
