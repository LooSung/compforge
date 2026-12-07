# Receipt Summary · 영수증 요약

- Slug: `receipt-summary` · Kind: component · Category: `completion` (Completion and rewards)
- Summary: An order at a glance.
- Summary (ko): 주문 내역을 한눈에 정리

A receipt summary puts the amount paid and the payment method at the top and lets people expand the items with one press. Amounts align right with fixed-width digits, and discounts show a minus sign along with color.

## When to use

- Order complete screens or order detail pages.
- There are several items and the total comes first.
- Discounts and shipping affect the amount.

## When not to use

- There's only one item (just show the total).
- The cart before payment (use an editable list).
- Documents with a fixed format, such as tax invoices.

## Accessibility

- The expand items button has aria-expanded and aria-controls.
- Total rows pair names and amounts in a dl.
- Discounts have a minus sign, so they're clear without color.
- tabular-nums lines up the digits of amounts.

## Alternatives

- [Success Screen](success-screen.md) — Showing the result and next steps together.
- [Data Table](data-table.md) — Comparing many orders.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/receipt-summary)
