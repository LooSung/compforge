# Gantt Chart · 간트 차트

- Slug: `gantt-chart` · Kind: component · Category: `data-viz` (Data visualization)
- Summary: Drawing tasks as bars on a date axis, pushing linked tasks when one grows.
- Summary (ko): 작업 기간을 막대로 그리고, 한 작업이 늘면 이어진 작업도 함께 밀기

A Gantt chart draws tasks as bars on a date axis so their start and end show at a glance. Tasks that wait for another are linked, so lengthening one bar pushes the ones after it and the new end date shows at once.

## Origin

Named after Henry Gantt, who drew bar schedules in the 1910s to plan factory work.

## When to use

- Planning work where each task has a length and tasks depend on each other.
- People need to see how one delay changes the whole plan.
- Several people work to the same schedule and deadline.

## When not to use

- Only the status of each task matters, not its dates (use a kanban board).
- Recording what happened in order (use a timeline).
- There are hundreds of tasks and the bars no longer fit on one screen.

## Accessibility

- Make each bar's end handle a button that grows or shrinks by a day with ←/→.
- Include the task name and its current length in the handle's name.
- Announce which tasks moved and the new end date with role="status".
- Report pushed bars in the status text as well as colour, and list every period in a table.

## Alternatives

- [Kanban Board](kanban-board.md) — When task status matters more than dates.
- [Timeline](timeline.md) — Showing past events in order.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/gantt-chart)
