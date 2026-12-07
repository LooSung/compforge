# Spinner / Skeleton

[Spinner](../patterns/spinner.md) vs [Skeleton](../patterns/skeleton.md) · Selection and components

- Decide: Is the shape of the coming content known in advance? — If not → Spinner; If so → Skeleton
- Question (ko): 로딩 중에 콘텐츠 윤곽을 보여줄까?

Quietly signaling work in progress versus filling an area whose layout is known.

- Try: Request the same profile and compare what shows while you wait.

## Shared

- Shows while data is loading.
- Gives way to the real content once loading ends.
- Signals waiting, so the screen does not look stuck.

## Differences

| Label | Spinner | Skeleton |
| --- | --- | --- |
| Shows | A single spinning mark | Grey outlines where content will go |
| Suits | Inside buttons, short tasks | Areas with a known shape, such as cards and lists |
| When done | Content appears in its place | Content fills the same outlines |
| Example | Loading inside a save button | Placeholders for a profile photo and name |
