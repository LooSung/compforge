# Recipient Account · 받는 계좌 선택

- Slug: `recipient-account` · Kind: component · Category: `finance` (Money and verification)
- Summary: Take an account number and bank, and confirm by the holder's name.
- Summary (ko): 계좌번호와 은행을 받고 받는 분 이름으로 확인

A screen that takes the account number and bank for a transfer, or a recent account. It shows the holder's name before going on, so a mistyped number is caught.

## When to use

- Taking the account for a transfer by number and bank.
- Letting people confirm the account by the holder's name before sending.
- Sparing people from typing an account they send to often.

## When not to use

- Services that send by contact or user name (use people search).
- Moving money between your own accounts (pick from a list of accounts).
- Only one or two banks are supported (just take the number).

## Accessibility

- Make the bank choice radio buttons grouped by fieldset and legend.
- Announce the holder's name as a status message so it is read once the number and bank are set.
- When no account is found, disable Next and say why in words.

## Alternatives

- [Combobox](combobox.md) — Finding the recipient by name or contact.
- [Radio Card](radio-card.md) — Choosing among a few of your own accounts.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/recipient-account)
