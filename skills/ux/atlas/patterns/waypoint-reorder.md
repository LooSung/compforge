# Waypoint Reorder · 경유지 순서 편집

- Slug: `waypoint-reorder` · Kind: component · Category: `list-table` (Lists and tables)
- Summary: Reordering an itinerary so map numbers, route and leg times follow.
- Summary (ko): 일정 목록의 순서를 바꾸면 지도 번호·경로·소요 시간이 함께 바뀜

Waypoint reorder lets people drag the stops of a trip or delivery route into a new order; pin numbers, the route line and each leg's travel time redraw together. A selected stop stays selected wherever it moves.

## When to use

- Order changes travel distance and time, as in trip plans, delivery routes or tours.
- People refine a route while looking at the list and the map together.
- Arranging a few stops by hand works better than automatic optimisation.

## When not to use

- The order has nothing to do with a map (use a sortable list).
- There are dozens of stops, too many to order by hand (offer automatic route optimisation).
- The route only has an origin and a destination.

## Accessibility

- Make each drag handle a named button ("Reorder Café. Use the up and down arrows") that ↑/↓ moves.
- Keep focus on the handle after a move so people can keep moving the stop.
- Announce the total travel time with role="status" so the effect of a change is heard.
- Give the map role="img" and a name, and make the same information readable in the list (numbers, names, leg times).

## Alternatives

- [Sortable List](sortable-list.md) — Reordering a list with no map.
- [Drag and Drop](drag-and-drop.md) — Moving items into another list or area.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/waypoint-reorder)
