# Button · 버튼

- Slug: `button` · Kind: component · Category: `button` (Buttons and states)
- Summary: The hierarchy and states of primary, secondary, and text buttons.
- Summary (ko): 주요, 보조, 텍스트 버튼의 위계와 상태

Buttons with three levels of emphasis put the actions on a screen in order. Only the most important action gets the primary button, and each button looks different on hover, on press, and on keyboard focus.

## When to use

- The most important action on the screen, such as Save or Send.
- Alternative actions (Later, Cancel) appear alongside.
- It must be obvious that something can be pressed.

## When not to use

- It moves to another page (use a link).
- A state that turns on and off (use a toggle button or a switch).
- One area needs several primary buttons (sort out the hierarchy first).

## Accessibility

- Set type on native button elements so they don't submit a form by accident.
- The keyboard focus ring shows only with :focus-visible, so it doesn't bother mouse users.
- The slight shrink on press turns off with reduced motion.
- Keep text contrast at 4.5:1 or more and heights of 32–40px so they're easy to press.

## Alternatives

- [Icon Button](icon-button.md) — Space is tight and an icon conveys the meaning.
- [Toggle Button](toggle-button.md) — The pressed state must persist.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/button)
