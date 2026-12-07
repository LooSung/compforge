# System Permission Dialog · 시스템 권한 요청

- Slug: `system-permission-dialog` · Kind: component · Category: `onboarding` (First run)
- Summary: The step where the device takes the permission decision.
- Summary (ko): 기기에서 권한 결정을 받는 단계

A system permission dialog is the window the device itself shows after the app explains why. The app can't change its look, only its message, so write one exact sentence about what the permission is for, and prepare the next screen for each outcome.

## When to use

- People pressed a feature that needs the permission themselves.
- After they saw the app's explanation of the permission.
- You can handle every outcome: allowed, partly allowed, and denied.

## When not to use

- As soon as the app opens, for no reason.
- In features that work without the permission.
- You'd block the app if people refuse.

## Accessibility

- The example connects role=alertdialog with its title and description.
- The real device window's accessibility is handled by the operating system.
- Announce the result on screen with role=status.
- Write the description to say specifically what it's used for.

## Alternatives

- [Permission Priming](permission-priming.md) — Explaining the reason before the device asks.
- [Limited Access](limited-access.md) — Only selected photos were allowed.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/system-permission-dialog)
