# Time Slots · 시간 슬롯

- Slug: `time-slots` · Kind: component · Category: `special-input` (Special input)
- Summary: Choosing one of the times open for booking.
- Summary (ko): 예약 가능한 시간대 중 하나를 선택

Time slots show bookable times as a grid of buttons and mark the taken ones as full. Once a time is chosen, the booking button names it, which prevents mistakes.

## When to use

- Bookings by the hour, such as a hair salon, clinic, or consultation.
- Availability differs by time.
- There are about ten slots a day.

## When not to use

- Any time can be set (use a time picker).
- There are a great many slots (split them into morning and afternoon).
- People need to choose several consecutive times.

## Accessibility

- Each time is a native radio, moved with the arrow keys, and the fieldset legend gives the date.
- Full times are disabled and show "Full" in words.
- Put the chosen time in the booking button's name ("Book 11:00").
- Announce the booking result with role="status".

## Alternatives

- [Time Picker](time-picker.md) — Setting a time regardless of availability.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/time-slots)
