# Service Booking · 서비스·담당자·시간 예약

- Slug: `service-booking` · Kind: component · Category: `booking` (Booking)
- Summary: Keeping staff and time that still fit when the service changes, releasing only what does not.
- Summary (ko): 서비스를 바꿔도 맞는 담당자·시간은 유지하고 안 맞는 것만 풀기

Service booking chooses a service, a staff member and a start time that affect each other. Changing the service keeps the staff member and time if they still fit; only what no longer fits is released, with the reason and the next time that works.

## When to use

- Each service takes a different time and is offered by different staff, as in salons, clinics or consultations.
- Earlier choices change the options available later.
- People often switch services to compare.

## When not to use

- There is a single service and only the time is chosen (use time slots).
- Staff are assigned automatically rather than chosen.
- There are too many options to show their effects on one screen (use a multi-step form).

## Accessibility

- Make service, staff and time radio groups, each in a fieldset with a legend.
- Disable staff and times that cannot be chosen but keep them in place, so people can tell why.
- Announce why a choice was released and the next possible time with role="status".
- Mark the next possible time with a "Next available" label, not a coloured border alone.

## Alternatives

- [Time Slots](time-slots.md) — Choosing only a time, with no service or staff.
- [Multi-step Form](multi-step-form.md) — Collecting choices step by step.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/service-booking)
