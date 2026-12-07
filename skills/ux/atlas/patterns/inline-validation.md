# Inline Validation · 인라인 오류

- Slug: `inline-validation` · Kind: component · Category: `feedback` (Notifications and feedback)
- Summary: A message right below a field that says what's wrong.
- Summary (ko): 입력 필드 바로 아래에서 무엇이 잘못됐는지 알려주는 메시지
- Compare: [Helper Text / Error Message](../comparisons/helper-text-error-message.md)

Inline validation shows why an input is wrong and how to fix it right below that field, so people know at once where to make the change.

## When to use

- The value has a fixed format, such as an email or phone number.
- You flag missing required fields before submitting.
- You explain input rules up front, such as password rules.

## When not to use

- You'd show an error on every keystroke before people finish typing.
- The error has nothing to do with a specific field, such as a server outage.
- The message gives no fix, such as "Invalid input".

## Accessibility

- Connect a &lt;label> to the field and don't use the placeholder in place of a label.
- On error, set aria-invalid and connect the hint and the error message with aria-describedby.
- Make the error area aria-live so new errors are read out.
- Show errors with an icon and words, not color alone, and say how to fix them.

## Alternatives

- [Alert Banner](alert-banner.md) — An error for the whole form or the system.
- [Toast](toast.md) — A result such as a successful submission.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/inline-validation)
