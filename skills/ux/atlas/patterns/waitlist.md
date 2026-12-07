# Waitlist · 대기 명단 등록

- Slug: `waitlist` · Kind: component · Category: `booking` (Booking)
- Summary: Joining the waitlist for a sold-out session, with the place in line and payment deadline.
- Summary (ko): 매진된 회차에 대기를 걸고, 순번과 결제 마감 조건을 미리 알리기

A waitlist lets people ask for a seat alert on a sold-out session. A session that still has seats is offered first; joining shows the current place in line and how long there is to pay after an alert, and leaving takes one press.

## When to use

- Bookings such as shows, classes or stays have a capacity and cancellations happen.
- Demand should still be captured after selling out.
- Freed seats need to go out in a fair order.

## When not to use

- Seats are still on sale (use a seat map).
- A product has no known restock date (use a restock alert).
- Seats are given out by lottery, so there is no place in line.

## Accessibility

- Make the sold-out sessions a radio group and write how many are waiting.
- Name the seat buttons "Fewer seats" and "More seats".
- Announce the place in line with role="status" after joining.
- Put the payment deadline and the leave button right below the place in line.

## Alternatives

- [Seat Map](seat-map.md) — Letting people pick a seat while there are seats.
- [Permission Priming](permission-priming.md) — Asking for notification permission before sending seat alerts.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/waitlist)
