# Alert Dialog · 얼럿 다이얼로그

- Slug: `alert-dialog` · Kind: component · Category: `overlay` (Overlays)
- Summary: An urgent message that needs a response.
- Summary (ko): 응답이 필요한 긴급한 알림 창
- Compare: [Alert / Confirmation Dialog](../comparisons/alert-confirmation-dialog.md), [Alert Dialog / Toast](../comparisons/alert-dialog-toast.md)

An alert dialog reports something people must know and answer now, such as an expiring session or a failed payment. The system usually opens it, not a click, and clicking the backdrop does not close it.

## When to use

- You report an urgent, time-bound situation, such as an imminent sign-out or work about to be lost.
- You must get a response before people continue.
- The system has to raise a warning without anyone clicking.

## When not to use

- You're asking whether to run the button people just pressed (use a confirmation dialog).
- It's a light notice that's fine to miss.
- It's status information that can stay on screen without a response (use an alert banner).

## Accessibility

- role="alertdialog" with aria-labelledby and aria-describedby reads the title and description as soon as it opens.
- showModal() blocks the background, and clicking the backdrop doesn't close it. Esc counts as the cancel response (sign out).
- On open, focus goes to the button that resolves the situation (Stay signed in).
- Give the countdown role="timer" so it isn't read every second, and say in the description what happens when time runs out.

## Alternatives

- [Confirmation Dialog](confirmation-dialog.md) — Asking whether to continue something people started.
- [Alert Banner](alert-banner.md) — A warning that stays visible without a response.
- [Toast](toast.md) — A result that can show briefly and disappear.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/alert-dialog)
