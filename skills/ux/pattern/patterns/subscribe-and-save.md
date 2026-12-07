# Subscribe and Save · 정기 배송 주기 선택

- Slug: `subscribe-and-save` · Kind: component · Category: `checkout` (Orders and payment)
- Summary: One-time and subscription prices side by side, with delivery dates that follow the interval.
- Summary (ko): 한 번 구매와 정기 배송 가격을 나란히 두고, 주기를 바꾸면 다음 배송일을 바로 갱신하기

Subscribe and save shows the one-time and subscription prices side by side and asks for a delivery interval when subscribing. Changing the interval updates the next delivery dates and the four-week cost at once, and the skip and cancel terms sit above the button.

## When to use

- Selling products people buy again regularly, such as coffee, groceries or pet food.
- A subscription discount keeps repeat purchases going.
- People use the product at different rates and need to choose an interval.

## When not to use

- The product lasts a long time after one purchase.
- Choosing a recurring service plan (use a pricing plan comparison).
- The intent is to pre-select the subscription by default (a dark pattern).

## Accessibility

- Make the purchase type and the interval radio groups.
- Do not pre-select the subscription.
- Announce new delivery dates and cost with role="status".
- Place the skip and cancel terms where they are read before the button.

## Alternatives

- [Cart](cart.md) — Taking one-time purchases only.
- [Subscription Cancellation](subscription-cancellation.md) — Designing how the subscription stops.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/subscribe-and-save)
