# Kanban Board · 칸반 보드

- Slug: `kanban-board` · Kind: component · Category: `list-table` (Lists and tables)
- Summary: Cards in columns by status.
- Summary (ko): 상태별 열로 나눈 카드

A kanban board places tasks as cards in columns by status and moves them to the next status by dragging. For people who can't drag, each card also has buttons to move it to the previous or next column.

## Origin

From the Japanese kanban (看板, signboard). Toyota's production system managed the flow of work with cards, and the method moved over to managing software work.

## When to use

- Managing work that flows through states such as to do, in progress, and done.
- A team follows progress together.
- There aren't many cards.

## When not to use

- There are only two states (use a checklist).
- Small screens (use a list split into status tabs).
- There are hundreds of cards (use a table or a filtered list).

## Accessibility

- Each card has "Move to …" buttons that do the same as dragging.
- Announce the result of a move with role="status".
- Columns are sections with a name and a card count.
- The column to drop into is marked with a border and background.

## Alternatives

- [Sortable List](sortable-list.md) — Only reordering within one list.
- [Selectable Table](selectable-table.md) — Changing the status of many items at once.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/kanban-board)
