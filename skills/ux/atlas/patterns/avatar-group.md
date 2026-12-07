# Avatar Group · 아바타 그룹

- Slug: `avatar-group` · Kind: component · Category: `indicator` (Indicators)
- Summary: Several people, overlapping.
- Summary (ko): 겹쳐 보이는 여러 사람

An avatar group overlaps several people's avatars and shortens the rest to a number such as "+3". It shows who's involved even in a tight space.

## When to use

- Project members, people something was shared with, or people who liked it.
- Space is tight and only a few people can show.
- The number of people is important information.

## When not to use

- Everyone must be checked (use a list).
- Only one person shows (use an avatar).
- Each person must be opened (a list is easier).

## Accessibility

- The whole group is one image with one name ("Kim Haneul, Lee Doyun, Park Seojun, and 2 others"), so faces aren't read one by one.
- The "+N" number is included in the name.
- White borders separate the overlapping faces.
- The add button is named "Add member".

## Alternatives

- [Avatar](avatar.md) — Showing one person.
- [List](list.md) — Showing everyone.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/avatar-group)
