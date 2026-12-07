# Avatar · 아바타

- Slug: `avatar` · Kind: component · Category: `indicator` (Indicators)
- Summary: A photo or initials that stand for a person.
- Summary (ko): 사람을 나타내는 사진이나 이니셜

An avatar shows a person as a photo in a small circle, and falls back to the first letter of their name when there's no photo or it fails to load. The same person always gets the same color.

## Origin

From the Sanskrit avatāra, the form a god takes on descending to earth. Through the 1985 game Ultima IV and the 1992 novel Snow Crash, it came to mean the picture that stands for you online.

## When to use

- Places where people appear, such as comments, assignees, or chat partners.
- People without photos still need to be told apart.
- It's used at several sizes.

## When not to use

- Things that aren't people (use an icon).
- The name must be visible (use it with the name in text).
- The photo is used to verify identity (show it larger).

## Accessibility

- Both the photo's alt and the initials' aria-label use the name.
- If the photo fails to load, onError switches to initials so no broken image remains.
- The initials are aria-hidden so the name isn't read twice.
- The color comes from the name, so the same person always gets the same color.

## Alternatives

- [Avatar Group](avatar-group.md) — Showing several people together.
- [Presence](presence.md) — Also showing whether someone is online.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/avatar)
