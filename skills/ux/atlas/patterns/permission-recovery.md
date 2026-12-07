# Permission Recovery · 권한 거절 후 복구

- Slug: `permission-recovery` · Kind: component · Category: `onboarding` (First run)
- Summary: A way to turn it back on after a refusal, and an alternative.
- Summary (ko): 거절 뒤 다시 켜는 길과 대체 행동

Permission recovery says what won't work after a refusal and offers Allow again if the device can still ask, or Open settings if it can't. A way to continue without the permission, such as typing an address, sits beside it.

## When to use

- Features with another way after a refusal, such as location or camera.
- The moment people press that feature again.
- People must be sent to the device settings.

## When not to use

- You'd keep asking again after a refusal.
- You'd only block, with no alternative.
- Full-screen walls that block the whole app.

## Accessibility

- The guidance area is role=status, so it's read when it appears.
- The button names state the actual action: Allow again and Open settings.
- The alternative button announces with aria-expanded whether its input opened.
- The address field gets a name with aria-label.

## Alternatives

- [Permission Denied](permission-denied.md) — The whole screen depends on the permission.
- [Permission Priming](permission-priming.md) — Before the first request.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/permission-recovery)
