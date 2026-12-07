# Mention · 멘션

- Slug: `mention` · Kind: component · Category: `reaction-share` (Reactions and sharing)
- Summary: Calling someone with @.
- Summary (ko): @로 사람 부르기

A mention input lists matching people when @ is typed in a comment and inserts @name for the one chosen. Focus stays in the field while the list is open, so typing can continue.

## When to use

- Comments or messages in collaboration tools.
- A specific person must be notified.
- Spaces with a set group of participants.

## When not to use

- Forms for choosing recipients (use send/forward).
- Places where letting anyone call anyone would be a problem, such as public boards.
- So many people that names collide.

## Accessibility

- The input is a combobox and the list a listbox.
- Arrow keys move, Enter or Tab inserts, and Esc closes.
- The current option is announced with aria-activedescendant.
- When no one matches, it says so in words.

## Alternatives

- [Combobox](combobox.md) — Choosing a value from a list while typing.
- [Tag Input](tag-input.md) — Collecting values as chips.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/mention)
