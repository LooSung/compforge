# Confirmation Message · 제출 완료 안내

- Slug: `confirmation-message` · Kind: component · Category: `feedback` (Notifications and feedback)
- Summary: What happens next, shown after a form is sent.
- Summary (ko): 폼을 보낸 뒤 다음 단계 안내

A confirmation message replaces a sent form with the result and the next steps: what was received, when and how people will hear back, and what they can do now.

## When to use

- Processing continues after sending, as with inquiries, applications, and orders.
- There's information people will need later, such as a reference number or expected time.
- You need to say what to do after sending.

## When not to use

- A short result is enough, as when saving settings (use a toast).
- People need to keep working on the same screen.
- Sending failed (use an error summary or alert banner).

## Accessibility

- When the form disappears, move focus to the result heading so keyboard and screen reader users don't lose their place.
- Write the heading as a sentence about what happened ("Your inquiry was sent").
- The check icon is decorative, so it's aria-hidden.
- Pressing the next action (write another inquiry) returns focus to the input.

## Alternatives

- [Toast](toast.md) — Briefly reporting a result without changing the screen.
- [Error Summary](error-summary.md) — Sending failed and there are fields to fix.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/confirmation-message)
