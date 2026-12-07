# Emoji Reaction · 이모지 반응

- Slug: `emoji-reaction` · Kind: component · Category: `reaction-share` (Reactions and sharing)
- Summary: Reacting with one of several feelings.
- Summary (ko): 여러 감정으로 반응
- Compare: [Like / Reaction](../comparisons/like-reaction.md)

Emoji reactions place chips with an emoji and a count under a message, and pressing one adds or removes your reaction. A plus button opens a small picker for a new reaction.

## When to use

- Messages in chat or collaboration tools.
- Reacting lightly without a reply.
- You want to tell a few feelings apart.

## When not to use

- Only one of two answers is needed (use was this helpful).
- Ratings that need a score.
- There are so many emoji that choosing gets hard.

## Accessibility

- Chips are aria-pressed toggles whose names include the feeling and the count.
- The emoji themselves are aria-hidden, so only the names are read.
- The add button announces the picker's state with aria-expanded.
- The picker closes with Esc.

## Alternatives

- [Like Button](like-button.md) — A single expression of agreement is enough.
- [Long Press](long-press.md) — Keeping the reaction menu hidden.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/emoji-reaction)
