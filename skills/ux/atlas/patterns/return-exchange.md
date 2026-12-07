# Return and Exchange · 반품·교환 신청

- Slug: `return-exchange` · Kind: component · Category: `checkout` (Orders and payment)
- Summary: Returning or exchanging part of an order, with shipping costs shown by reason.
- Summary (ko): 주문 일부만 골라 교환·반품하고, 사유에 따라 배송비 부담을 미리 보여 주기

Return and exchange lets people pick which items of an order to exchange or return. Who pays shipping depends on the reason, so the fee and refund are written out before the request is sent, and an exchange waits until the new size is chosen.

## When to use

- Orders hold several items and people often send back only some.
- Who pays shipping depends on the reason.
- Products have options such as size or colour to exchange into.

## When not to use

- The order has not shipped and can simply be cancelled (use order cancellation).
- The product is digital and cannot be returned.
- People only want to check delivery (use order tracking).

## Accessibility

- Label each item's checkbox with its name.
- Make exchange or return a radio group, and the reason and new size named selects.
- Announce changes to the fee and refund with role="status".
- Say in the button text why a request cannot be sent yet.

## Alternatives

- [Order Cancellation](order-cancellation.md) — Cancelling before the order ships.
- [Order Tracking](order-tracking.md) — Seeing where a shipment is.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/return-exchange)
