# Disabled Button · 비활성 버튼

- Slug: `disabled-button` · Kind: component · Category: `button` (Buttons and states)
- Summary: A button that says why it can't be pressed.
- Summary (ko): 못 누르는 이유를 알려 주는 버튼

A disabled button doesn't just look faded: it says right below why it can't be pressed yet. Pressing it anyway highlights the reason so people know what to do.

## When to use

- It can be pressed only after conditions are met, such as accepting terms or filling required fields.
- It's hard to guess why it's blocked.
- Keyboard and screen reader users also need the reason.

## When not to use

- Showing errors after a press would work better (use an error summary).
- It can never be pressed for lack of permission (hide it or explain the permission).
- The reason is already clear on screen.

## Accessibility

- Use aria-disabled instead of disabled so it can take focus, with the reason read through aria-describedby.
- Pressing it announces the reason again with role="alert" and highlights it with color and weight.
- Once the conditions are met, the reason disappears and the button works right away.
- The faded button keeps its text contrast.

## Alternatives

- [Error Summary](error-summary.md) — Gathering fields to fix after a press.
- [Button](button.md) — The basic button, always pressable.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/disabled-button)
