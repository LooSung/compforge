# Invite Dialog · 초대하기

- Slug: `invite-dialog` · Kind: component · Category: `reaction-share` (Reactions and sharing)
- Summary: Inviting people to work together by email.
- Summary (ko): 이메일로 함께 쓸 사람 초대

An invite dialog turns an email address into a removable chip when people press Enter or a comma. Malformed addresses don't become chips and show an error, and the send button says how many people are being invited.

## When to use

- Bringing people into a team or project.
- Inviting several people at once.
- Email invites sit alongside an invite link.

## When not to use

- Handing out a link is enough (use copy link).
- Importing a whole contact list to send in bulk.
- Adding people directly without their consent.

## Accessibility

- The input connects to a label, and errors are tied with aria-describedby.
- Each chip has a remove button that includes the email address.
- Backspace removes the last chip.
- When there's no one to send to, the button is disabled.

## Alternatives

- [Copy Link](copy-link.md) — Handing out an invite link.
- [Tag Input](tag-input.md) — An input that collects several values as chips.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/invite-dialog)
