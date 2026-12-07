# Snackbar · 스낵바

- Slug: `snackbar` · Kind: component · Category: `feedback` (Notifications and feedback)
- Summary: A result with one action to go on with.
- Summary (ko): 결과와 이어서 할 동작 하나를 함께 알림
- Compare: [Toast / Snackbar](../comparisons/toast-snackbar.md)

A snackbar briefly shows a result at the bottom of the screen with one action to go on with. It suits optional actions, like viewing the item just added or undoing what was just done.

## When to use

- Telling a result and leading to the next screen.
- Offering a short chance to undo.
- There is only one action, and it is optional.

## When not to use

- There is only a result and nothing to press (use a toast).
- An answer is needed (use a confirmation dialog).
- There are two or more actions.

## Accessibility

- The text goes into an always-mounted aria-live="polite" region, so it is read without moving focus.
- Hovering or focusing the button pauses the auto-dismiss (WCAG 2.2.1).
- The same action is available elsewhere on the screen.

## Alternatives

- [Toast](toast.md) — Telling only the result, briefly.
- [Undo](undo.md) — Bringing back work that becomes final after a while.
- [Alert Banner](alert-banner.md) — Information that must not disappear.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/snackbar)
