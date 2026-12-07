# Comment Thread · 댓글 스레드

- Slug: `comment-thread` · Kind: component · Category: `reaction-share` (Reactions and sharing)
- Summary: A conversation with replies.
- Summary (ko): 답글이 달리는 대화

A comment thread indents replies one level under each comment. Replies fold behind "View 2 replies", and pressing Reply opens a field right under that comment.

## When to use

- Comments on posts or documents.
- People need to know who replied to whom.
- There are enough comments that some should be folded.

## When not to use

- Real-time conversation (use chat).
- Discussions where replies to replies run deep (use a flat list with quotes).
- Screens with hardly any comments.

## Accessibility

- Each comment is an article named after its author.
- The view replies and reply buttons have aria-expanded.
- When the reply input opens, it takes focus.
- Replies are set apart with a line as well as indentation.

## Alternatives

- [Mention](mention.md) — Calling someone instead of replying.
- [Accordion](accordion.md) — Folding and unfolding content.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/comment-thread)
