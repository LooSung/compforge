# Transfer List · 트랜스퍼 리스트

- Slug: `transfer-list` · Kind: component · Category: `selection` (Selection controls)
- Summary: Pick items by moving them between two lists.
- Summary (ko): 두 목록 사이로 항목을 옮겨 고르는 선택

A transfer list sets the full list and the chosen list side by side, and moves ticked items across with the buttons in between. Even a long pick stays visible as a list.

## When to use

- Picking several items from a long list and keeping them apart, such as who gets alerts or which columns show.
- Comparing what is chosen with what is left, side by side.
- So many items are chosen that a row of chips gets unwieldy.

## When not to use

- Fewer than about ten items, where a checkbox list is enough.
- Narrow phone screens (the two lists cannot sit side by side).
- The order of the picks matters (pair it with a sortable list).

## Accessibility

- Split the two lists with fieldset and legend so people know which list they are in.
- The › and ‹ buttons get an aria-label such as "Add selected people".
- With nothing to move, the button is disabled so people know it cannot be pressed.

## Alternatives

- [Multi-select](multi-select.md) — Searching and picking several as chips.
- [Checkbox](checkbox.md) — Picking several from a short list.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/transfer-list)
