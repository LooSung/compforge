# Shake on Error · 흔들림 오류

- Slug: `shake-on-error` · Kind: component · Category: `motion` (Transitions and motion)
- Summary: Shaking a wrong input side to side.
- Summary (ko): 틀린 입력을 좌우로 흔들어 알리기

Shake on error wiggles a field briefly side to side, like shaking a head, when a password is wrong. The shake is only emphasis, so a red border and an error message appear with it.

## When to use

- Fields that must be retyped when wrong, such as passwords or verification codes.
- Errors must be reported right after submitting.
- The error is close to where people are looking.

## When not to use

- Reporting errors in several fields at once (use an error summary).
- Checking in real time while typing (use inline validation).
- There's only a shake and no error message.

## Accessibility

- Connect the error message to the field with aria-invalid and aria-describedby.
- The error message has role=status, so screen readers hear it too.
- With reduced motion, it doesn't shake; only the color and message change.
- The error is stated in words, not only color, so people who can't tell colors apart still know.

## Alternatives

- [Inline Validation](inline-validation.md) — Showing errors on each field right away.
- [Error Summary](error-summary.md) — Gathering several errors in one place.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/shake-on-error)
