# Button Group · 버튼 그룹

- Slug: `button-group` · Kind: component · Category: `button` (Buttons and states)
- Summary: Related buttons joined into one block.
- Summary (ko): 관련 버튼을 한 덩어리로 붙여 배치

A button group joins buttons used together, such as previous, today and next, inside one border. Each button keeps its own action, and none stays pressed.

## When to use

- Grouping two to four actions used together, such as previous, today and next.
- Gathering actions on the same object in a toolbar.
- The buttons' relationship gets lost when they stand apart.

## When not to use

- One option stays pressed (use a segmented control).
- One main action with more in a menu (use a split button).
- Joining actions of different kinds, such as save and delete.

## Accessibility

- Give role="group" a name such as "Change month" to say what the set is for.
- Symbol buttons such as ‹ and › get an aria-label such as "Previous month".
- Announce the new month with aria-live so people hear what the button did.

## Alternatives

- [Split Button](split-button.md) — Attaching a menu of other actions to a main action.
- [Toggle Button](toggle-button.md) — Switching a state on and off.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/button-group)
