# Message Retry · 전송 실패와 재전송

- Slug: `message-retry` · Kind: component · Category: `messaging` (Messaging)
- Summary: Mark a message that failed to send and send it again as is.
- Summary (ko): 보내지 못한 메시지를 표시하고 그대로 다시 보냄

A message that could not be sent because the connection dropped is marked in red with "Not sent", and can be resent or deleted right there. What people wrote never disappears without a word.

## When to use

- Chats used where the connection often drops, such as on the subway or in a lift.
- Telling people a message they thought was sent did not go.
- Letting people resend it as is instead of writing it again.

## When not to use

- Light signals that can retry on their own several times right away (such as read receipts).
- Input errors that must be caught before sending (use field validation).
- Requests that must not run twice, such as payments (check the result before retrying).

## Accessibility

- Give the sending and not sent icons their own readable names.
- Mark failure not only in red but with a ! icon and the words "Not sent".
- Put retry and delete right under the message so it is clear what is being resent.

## Alternatives

- [Offline State](offline-state.md) — Saying the connection itself is lost.
- [Snackbar](snackbar.md) — Briefly reporting a failure with a retry button.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/message-retry)
