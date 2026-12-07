# Order Cancellation · 주문 취소

- Slug: `order-cancellation` · Kind: component · Category: `checkout` (Orders and payment)
- Summary: Cancellation that calculates the refund in advance.
- Summary (ko): 환불 금액을 미리 계산해 보여 주는 취소

Order cancellation lets people choose the items to cancel and a reason, then calculates the expected refund before they submit. It also lists discounts taken back because coupon conditions no longer hold, and how the refund is paid.

## When to use

- Canceling part or all of an order.
- Coupons or points affect the refund amount.
- The refund method and timing must be stated.

## When not to use

- Shipping has started and it becomes a return.
- You'd hide the cancel button so it's hard to find (see the roach motel).
- Irreversible actions processed without confirmation.

## Accessibility

- The items to cancel are checkboxes grouped in a fieldset.
- The expected refund is read via aria-live when it changes.
- The button stays disabled until items and a reason are chosen.

## Alternatives

- [Roach Motel](roach-motel.md) — The dark pattern of making cancellation hard.
- [Receipt Summary](receipt-summary.md) — Showing the details after cancellation.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/order-cancellation)
