# Active Sessions · 로그인 기기 관리

- Slug: `active-sessions` · Kind: component · Category: `auth` (Sign-up and sign-in)
- Summary: Reviewing signed-in devices and revoking unfamiliar sessions remotely.
- Summary (ko): 계정에 로그인된 기기 목록을 확인하고 낯선 기기를 원격 로그아웃하는 화면

Active sessions lists every device currently logged into an account with its location and last activity, marking the current device so users can safely sign out other sessions.

## When to use

- Services where users sign in across multiple devices such as laptops, phones, or shared computers.
- Account security screens where users need to revoke lost or unfamiliar sessions remotely.
- Distinguishing the current device so users can sign out all other devices safely.

## When not to use

- Single-session products that do not allow concurrent device sign-ins.
- Public sites without user accounts.

## Accessibility

- Give each sign-out button an aria-label naming the device (for example, "Sign out Windows PC").
- Mark the current device clearly and omit its revoke button so users do not lock themselves out by mistake.
- Announce session revocations with role="status" so screen reader users hear the updated state.

## Alternatives

- [Connected Accounts](connected-accounts.md) — Managing linked OAuth or social providers rather than active devices.
- [Session Timeout Warning](session-timeout.md) — Warning before the current session expires from inactivity.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/active-sessions)
