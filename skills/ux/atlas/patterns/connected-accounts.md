# Connected Accounts · 연결된 계정

- Slug: `connected-accounts` · Kind: component · Category: `settings` (Settings and permissions)
- Summary: Account links that won't let you remove the last sign-in method.
- Summary (ko): 마지막 로그인 수단은 해제하지 못하게 막는 계정 연결

Connected accounts list outside accounts used for sign-in, such as Kakao and Google, to connect and disconnect. When an account has no password and only one connection, the disconnect button is locked with the reason, so people can't lose every way into their account by mistake.

## When to use

- Several social sign-ins are supported.
- People add or remove sign-in methods after joining.
- Some accounts were created without a password.

## When not to use

- Services with only one sign-in method.
- Handling device permissions (use permission priming).
- You wouldn't say what disconnecting changes.

## Accessibility

- Button names include the account name, so it's clear which row they belong to.
- A locked disconnect button is disabled, with the reason tied through aria-describedby.
- The connection state is also written out, not left to color.

## Alternatives

- [Social Sign-in](social-sign-in.md) — Choosing an outside account at first sign-in.
- [Permission Priming](permission-priming.md) — Asking for permissions a feature needs.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/connected-accounts)
