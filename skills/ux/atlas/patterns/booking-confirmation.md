# Booking Confirmation · 예약 확정

- Slug: `booking-confirmation` · Kind: component · Category: `booking` (Booking)
- Summary: The booking number, what was booked, the cancellation deadline and add to calendar.
- Summary (ko): 예약 번호, 예약 내용, 취소 기한과 캘린더 추가

The screen shown once a booking goes through. The booking number to quote can be copied, it shows what was booked and when along with the free cancellation deadline, and the stay downloads as a calendar file.

## When to use

- Finishing a booking with a set date and place, such as a stay, a restaurant or an appointment.
- Services where people quote a booking number when they get in touch.
- Conditions to know after booking, such as a free cancellation deadline.

## When not to use

- Ordinary orders with no date or place (use a success screen).
- Bookings still waiting for approval (show a pending state instead).
- Sending the details only by email or notification and closing the screen right away.

## Accessibility

- Name the section by its heading so it reads as the "Booking confirmed" region.
- Announce the copy button's new text so "Copied" is read after pressing it.
- Mark up the details as a description list (dl) so each label is read with its value.

## Alternatives

- [Success Screen](success-screen.md) — Finishing a task with no date or place.
- [Reschedule](reschedule.md) — Moving a confirmed booking to another date.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/booking-confirmation)
