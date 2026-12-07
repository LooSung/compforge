# Permission Denied · 권한 없음

- Slug: `permission-denied` · Kind: component · Category: `empty-error` (Empty states and errors)
- Summary: Why something can't be viewed and how to ask for access.
- Summary (ko): 볼 수 없는 이유와 요청 방법

Permission denied explains why people can't see what they opened and how to get access. It shows who can grant it and which account they're signed in with, and leads straight to a request.

## When to use

- Permissions differ by person, as with shared documents, folders, or team spaces.
- Problems from being signed in with another account are common.
- Access can be requested within the app.

## When not to use

- Content whose very existence must be hidden (respond with a 404).
- Paid features that are locked (use locked content).
- People aren't signed in (send them to sign-in).

## Accessibility

- After a request, announce the result ("We'll email you when it's approved.") with role="status".
- The request button turns disabled and its name changes to "Requested", stating the state in words.
- The lock icon is decorative, so it's aria-hidden.
- Show the signed-in account so people can notice for themselves if they chose the wrong one.

## Alternatives

- [Locked Content](locked-content.md) — It can be unlocked with payment or membership.
- [404 Page](not-found-page.md) — Even its existence mustn't be revealed.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/permission-denied)
