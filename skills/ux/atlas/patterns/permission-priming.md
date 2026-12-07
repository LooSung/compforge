# Permission Priming · 권한 요청 안내

- Slug: `permission-priming` · Kind: component · Category: `onboarding` (First run)
- Summary: Explaining why a permission is needed before the system asks.
- Summary (ko): 시스템 요청 전에 권한이 필요한 이유 알리기

Permission priming is the app's own screen explaining why it needs notifications, location, or the camera before the device asks. It appears at the moment of need, such as right after an order, and choosing Later skips the system prompt to save that one chance.

## When to use

- Right before asking for a permission with a clear reason, such as delivery notifications.
- Permissions that are hard to ask for again after one refusal.
- Features that also work without the permission.

## When not to use

- You'd ask for several permissions at once as soon as the app opens.
- Permissions whose reason you can't explain.
- You'd make Later impossible to choose.

## Accessibility

- Name the whole screen with its title.
- The reasons are split into a list, read one line at a time.
- The Allow and Later buttons differ in weight, but both are easy to press.
- Icons are decorative, so they're aria-hidden.

## Alternatives

- [System Permission Dialog](system-permission-dialog.md) — The step after, where the device asks.
- [Permission Recovery](permission-recovery.md) — Guidance after a refusal.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/permission-priming)
