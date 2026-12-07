# Pagination / Infinite Scroll

[Pagination](../patterns/pagination.md) vs [Infinite Scroll](../patterns/infinite-scroll.md) · Navigation and layout

- Decide: Will users need to find a particular spot again? — If so → Pagination; If they just keep reading → Infinite Scroll
- Question (ko): 쪽으로 이동할까, 아래로 계속 불러올까?

Returning to a specific place later versus loading more as people keep reading.

- Try: Page through the same order history, or keep loading it as you scroll down.

## Shared

- Splits a long list and shows it a part at a time.
- Loads less at once, so the first screen shows quickly.
- Needs to show whether more items remain.

## Differences

| Label | Pagination | Infinite Scroll |
| --- | --- | --- |
| Next items | Pressing a page number | Load as the user scrolls down |
| Finding a spot again | Easy, by page number | Easily lost on returning |
| Page footer | Easy to reach | Hard to reach |
| Suits | Search results, order history | Feeds, photo lists |
