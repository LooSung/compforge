# Rule Builder · 조건 빌더

- Slug: `rule-builder` · Kind: component · Category: `search-discovery` (Search and discovery)
- Summary: Adding conditions and switching between all and any to define an audience.
- Summary (ko): 조건을 더하고 모두 충족·하나 이상 충족을 바꿔 대상을 정의

A rule builder combines several conditions into one set and lets people choose how they combine: match all (intersection) or match any (union). The audience size is recalculated on every change, so the difference shows right away.

## When to use

- Defining a set from several combined conditions, such as a marketing audience, an automation rule or an alert condition.
- The difference between match all (intersection) and match any (union) should show immediately as a result count.
- The conditions are saved and reused, so the active ones must be visible at a glance.

## When not to use

- People only narrow search results for a moment and never need to choose how conditions combine (search filters are enough).
- Condition groups must be nested several levels deep (use group editing or a query editor).
- There are only two or three conditions that are always used together and fit in a few checkboxes.

## Accessibility

- Build the match switch from radio buttons grouped by fieldset and legend, so arrow keys change it and the current value is announced.
- Give each remove button a name that says which condition it removes, such as "Remove Lives in Seoul".
- After adding or removing a condition, return focus to the Add condition button so focus is never left on a removed element.
- Announce the audience size with role="status" so it is read out whenever the conditions change.

## Alternatives

- [Search Filters](search-filters.md) — Adding conditions to narrow results without choosing how they combine.
- [Filter Chip](filter-chip.md) — Turning a few frequent conditions on and off in one tap.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/rule-builder)
