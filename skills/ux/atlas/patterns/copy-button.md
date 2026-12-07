# Copy Button · 복사 버튼

- Slug: `copy-button` · Kind: component · Category: `button` (Buttons and states)
- Summary: Press to copy, then see the result.
- Summary (ko): 눌러서 복사하고 결과 표시

A copy button puts a link or code on the clipboard and briefly changes to "Copied" in place to confirm it. If copying is blocked, it says so too.

## When to use

- Text to be used as is, such as an invite link, coupon code, or install command.
- Long text that's hard to select.
- Long-press copying is a hassle on phones.

## When not to use

- Text people will edit (show it in an input field).
- The goal is sharing (use a share sheet).
- Sensitive values (consider the risk of what's left on the clipboard).

## Accessibility

- Announce the result with role="status" and change the button text to "Copied".
- If copying is blocked, say "Couldn't copy" so people can select it themselves.
- The read-only input selects everything on focus, so it can be copied by hand.
- After a moment it returns to its original state and can be pressed again.

## Alternatives

- [Icon Button](icon-button.md) — Just a copy icon when space is tight.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/copy-button)
