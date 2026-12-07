# Referral Reward · 친구 초대 보상

- Slug: `referral-reward` · Kind: component · Category: `rewards` (Events and rewards)
- Summary: Your invite code and how many friends are left to the reward.
- Summary (ko): 내 초대 코드와 보상까지 남은 친구 수

One card with your invite code and a copy button, a share link button, and how many more friends earn the reward. It shows at a glance what to do and what it earns.

## When to use

- Invite events that reward both sides when a friend joins.
- Showing what inviting a few more people earns.
- Offering both a code to enter and a link to share.

## When not to use

- Inviting without a reward (use an invite dialog).
- Bringing colleagues into a team or workspace (permissions are needed too).
- Reward rules too complex to explain in one line.

## Accessibility

- After copying, change the button text and announce it as a status message too.
- Read invite progress as text, such as "2 of 3 friends invited", instead of the bar shape.
- Where sharing is not supported, copy the link instead.

## Alternatives

- [Invite Dialog](invite-dialog.md) — Bringing people in without a reward.
- [Share Sheet](share-sheet.md) — Sending a link to many apps.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/referral-reward)
