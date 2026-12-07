# Optimistic UI / Skeleton

[Optimistic UI](../patterns/optimistic-ui.md) vs [Skeleton](../patterns/skeleton.md) · Selection and components

- Decide: Is it the result of something the user just did? — If so → Optimistic UI; If content is loading → Skeleton
- Question (ko): 성공 결과를 먼저 반영할까, 뼈대를 먼저 보여줄까?

Showing the expected success state immediately before the server replies versus displaying layout placeholders while data loads.

- Try: Compare instant optimistic updates on a like button with skeleton placeholders while fetching a list.

## Shared

- Makes waiting for the server feel shorter.
- Matches the real result once the response arrives.

## Differences

| Label | Optimistic UI | Skeleton |
| --- | --- | --- |
| When | After the user acts | While content loads |
| Shows first | The successful result | Grey outlines |
| On failure | Reverts and tells the user | Turns into an error state |
| Example | A like fills at once | List outlines draw first |
