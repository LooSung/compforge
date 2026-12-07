# Split Button · 분할 버튼

- Slug: `split-button` · Kind: component · Category: `button` (Buttons and states)
- Summary: A default action together with other options.
- Summary (ko): 기본 동작과 다른 선택지를 함께

A split button runs the common action in one press and offers similar actions behind the arrow beside it. It's for a family of actions, such as save and save as.

## When to use

- There's a clear default action with a few variations.
- Space is tight, as at the end of a toolbar or form.
- Most people use only the default action.

## When not to use

- The actions differ in kind (keep separate buttons).
- There's no default action (use a dropdown menu).
- There are many options.

## Accessibility

- Each button has its own name, and the arrow button has aria-haspopup="menu" and aria-expanded.
- The menu is role="menu"; ↑/↓ move and Enter runs.
- Closing with Esc or Tab returns focus to the arrow button.
- Clicking outside closes the menu.

## Alternatives

- [Dropdown Menu](dropdown-menu.md) — Just a menu with no default action.
- [Button](button.md) — One action with no options.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/split-button)
