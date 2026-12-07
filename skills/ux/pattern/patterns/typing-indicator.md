# Typing Indicator · 입력 중 표시

- Slug: `typing-indicator` · Kind: component · Category: `messaging` (Messaging)
- Summary: Three dots in a bubble while the other person writes a reply.
- Summary (ko): 상대가 답을 쓰는 동안 말풍선 안 점 세 개로 알림

Three dots move in a bubble while the other person writes a reply. It tells people an answer is coming so they do not ask again or close the window, and it goes away as soon as the reply arrives.

## When to use

- Saying the other person is writing, while waiting for an answer in a one-to-one chat or support chat.
- Showing that an AI or support agent reply is on its way.
- Keeping people from asking again or closing the window before the answer comes.

## When not to use

- Showing everyone who is typing in a busy group (the names keep changing and distract).
- Work that takes a long time to answer (show progress or an estimate).
- Services where showing typing puts pressure on people (let them turn it off).

## Accessibility

- Put "Kim Haneul is typing" in a polite live region so it is read once.
- The dots are decorative and hidden, and they hold still with reduced motion.
- Remove it as soon as the answer arrives so the two are not read together.

## Alternatives

- [Spinner](spinner.md) — The system, not a person, is working.
- [Unread Count](unread-count.md) — Saying whether the other person has read your message.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/typing-indicator)
