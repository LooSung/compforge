# Reschedule · 예약 변경

- Slug: `reschedule` · Kind: component · Category: `booking` (Booking)
- Summary: Keeping the current booking until the new time is confirmed, with the price difference up front.
- Summary (ko): 새 시간을 확정하기 전까지 기존 예약을 유지하고, 요금 차이를 미리 보여 주기

Reschedule moves an existing booking to another date or time. The current booking stays on screen and stays booked until the new time is confirmed, and a line before the button shows from and to with any difference such as weekend pricing.

## When to use

- Bookings such as salons, clinics or restaurants are often moved.
- Price or terms change by date.
- Cancelling and booking again could lose the place.

## When not to use

- Making the first booking (use service booking).
- The booking can only be cancelled, not moved.
- Several attendees' calendars need to be matched.

## Accessibility

- Make the date and the time radio groups, each in a fieldset with a legend.
- Disable the current slot and mark it "Current" in text.
- Announce the from–to change and any price difference with role="status".
- Put the new date and time in the button text.

## Alternatives

- [Service Booking](service-booking.md) — Making the first booking.
- [Time Slots](time-slots.md) — Picking only a new time.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/reschedule)
