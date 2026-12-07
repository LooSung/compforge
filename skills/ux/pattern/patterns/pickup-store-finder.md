# Pickup Store Finder · 장바구니 픽업 지점 찾기

- Slug: `pickup-store-finder` · Kind: component · Category: `checkout` (Orders and payment)
- Summary: Finding a store that can supply the whole cart, on a map and in a list.
- Summary (ko): 장바구니 전체를 픽업할 수 있는 지점을 지도와 목록에서 함께 찾기

A pickup store finder shows which stores can supply everything in the cart, as map pins and store cards together. Changing a quantity re-checks every store and shows the same shortage reason on pin and card; the chosen store stays chosen until the person picks another.

## When to use

- The whole cart must be collected from one store, as with click and collect.
- Stock differs by store, so changing quantities changes which stores work.
- People weigh distance and stock together when choosing a store.

## When not to use

- Orders are only delivered, so store stock does not matter (use an address form).
- There is a single product, and per-store stock on the product page is enough.
- There is only one store.

## Accessibility

- Make the store list a radio group in a fieldset with a legend; the map repeats the same information as decoration.
- Write shortages as reasons ("! 1 mug short") and use the same words on the pin and the card.
- Put the product name in each quantity button's name ("More mugs").
- Announce the chosen store's state (ready, or why it falls short) with role="status".

## Alternatives

- [Address Form](address-form.md) — Delivering home instead of collecting in store.
- [Low Stock Indicator](low-stock-indicator.md) — Showing how many of one product are left.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/pickup-store-finder)
