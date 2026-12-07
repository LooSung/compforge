# Order Tracking · 배송 조회

- Slug: `order-tracking` · Kind: component · Category: `checkout` (Orders and payment)
- Summary: Delivery status with times for past steps and the current step.
- Summary (ko): 지난 단계의 시각과 지금 단계를 보여 주는 배송 상태

Order tracking shows the steps from payment to delivery as an ordered list. Past steps keep their times and the current step is marked, with the expected delivery date and tracking number at the top to read and copy right away.

## When to use

- Checking delivery status after an order.
- Processes with fixed steps.
- An outside tracking number is shown too.

## When not to use

- Work where a progress percentage matters (use a progress bar).
- A single status line without steps (use a status badge).
- Showing the live location on a map.

## Accessibility

- The steps are an ol, with aria-current="step" on the current one.
- Screen reader text adds that it's the current step.
- Copying the tracking number is a button.

## Alternatives

- [Stepper / Step Indicator](stepper.md) — Showing input steps.
- [Timeline](timeline.md) — Showing records in time order.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/order-tracking)
