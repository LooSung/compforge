# Account Deletion · 회원 탈퇴

- Slug: `account-deletion` · Kind: component · Category: `auth` (Sign-up and sign-in)
- Summary: Deletion that shows what's lost and confirms by typing.
- Summary (ko): 잃는 것을 보여 주고 입력해서 확인하는 탈퇴

Account deletion shows what goes away with the account, asks optionally why people are leaving, and enables the button only after a set word is typed. Once requested, it says until when it can be undone.

## When to use

- Deleting an account and its data.
- Something is lost, such as reward points.
- It can be undone within a set period.

## When not to use

- You'd make canceling deliberately hard (see the roach motel dark pattern).
- You'd block it by making the reason required.
- Offering only deletion to people who just want a break.

## Accessibility

- The button stays disabled until the confirmation text is typed.
- What disappears is read as a list.
- The request result is read with role="status".

## Alternatives

- [Roach Motel](roach-motel.md) — The dark pattern of making cancellation hard.
- [Confirmation Dialog](confirmation-dialog.md) — A light confirmation that can be undone.
- [Hold to Confirm](hold-to-confirm.md) — Confirming by holding the button.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/account-deletion)
