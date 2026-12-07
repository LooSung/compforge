# Toast · 토스트

- Slug: `toast` · Kind: component · Category: `feedback` (Notifications and feedback)
- Summary: A short result message that appears and then disappears.
- Summary (ko): 잠깐 나타났다 사라지는 처리 결과 메시지
- Compare: [Alert Dialog / Toast](../comparisons/alert-dialog-toast.md), [Toast / Snackbar](../comparisons/toast-snackbar.md)

A toast briefly shows the result of an action at the top or bottom of the screen and disappears on its own. It confirms the result without interrupting the task.

## Origin

Named for the way it pops up from the edge of the screen and disappears, like bread popping out of a toaster. It's known as the name for MSN Messenger's notification windows in the early 2000s, and spread widely when Android released a Toast API of the same name in 2008.

## When to use

- You confirm an action with a clear result, such as saving, copying, or adding to a wishlist.
- It's a light notice and people can keep doing other things.

## When not to use

- It's an error or warning that must not be missed.
- The situation needs a decision.
- The message is long or comes with an action to press.

## Accessibility

- Add messages to an always-mounted aria-live="polite" region so screen readers read them.
- Hovering it pauses the auto-dismiss timer (WCAG 2.2.1).
- Don't tell success from failure by color alone; state the result in words.

## Alternatives

- [Snackbar](snackbar.md) — Giving one action along with the result.
- [Alert Banner](alert-banner.md) — Important information that must not disappear.
- [Modal Dialog](modal-dialog.md) — When a decision is needed.
- [Inline Validation](inline-validation.md) — An error in a specific field.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/toast)
