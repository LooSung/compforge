# Filter / Sort

[Filter](../patterns/search-filters.md) vs [Sort](../patterns/search-sort.md) · Menus and icons

- Decide: Does the number of items shown change? — If so → Filter; If only the order changes → Sort
- Question (ko): 보이는 항목을 거를까, 순서만 바꿀까?

Changing which items are in the results versus changing their order.

- Try: On the same product list, change which items show, or only their order.

## Shared

- Sits above a list and changes how the results are seen.
- The underlying data does not change.
- Shows which setting is applied.

## Differences

| Label | Filter | Sort |
| --- | --- | --- |
| Changes | Which items show | The order of items |
| Result count | Can shrink | Stays the same |
| At once | Several conditions together | One order |
| Example | Free delivery only | Lowest price first |
