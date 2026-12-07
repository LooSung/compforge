# Send Animation · 보냄 애니메이션

- Slug: `send-animation` · Kind: component · Category: `completion` (Completion and rewards)
- Summary: Marking the moment of sending with a short motion.
- Summary (ko): 보낸 순간을 짧은 움직임으로 표시

A send animation flies a paper plane up to the right when Send is pressed, brings a new one back, and raises the sent message at the bottom of the conversation. The motion is only a signal; the result stays as a message in the conversation.

## When to use

- Inputs where sending is frequent, such as chat or comments.
- You want to give an immediate sense of having sent.
- The sent result appears on the same screen.

## When not to use

- Sending is likely to fail but it would look like success.
- People leave the screen after sending, as with email.
- A long flight that blocks the next input.

## Accessibility

- The send button has only an icon, so it gets a name with aria-label.
- When the input is empty, the button is disabled.
- Sent messages are added to the conversation list (ol), so screen readers can check them.
- With reduced motion, the plane and bubble movements are skipped.

## Alternatives

- [Loading Button](loading-button.md) — Sending takes a while.
- [Success Checkmark](success-checkmark.md) — Announcing that sending is done in a big way.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/send-animation)
