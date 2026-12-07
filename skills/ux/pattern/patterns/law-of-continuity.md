# Law of Continuity · 연속성의 법칙

- Slug: `law-of-continuity` · Kind: concept · Category: `ux-laws` (UX laws)
- Summary: Things placed on one line are seen as one continuous flow.
- Summary (ko): 한 선 위에 놓인 것은 이어진 하나의 흐름으로 본다

A gestalt principle: elements along a line or curve are seen as one connected flow. Putting steps in one row and joining them with a line makes people read them in order without being told.

## Origin

Max Wertheimer described it as "good continuation" in his 1923 paper on the principles of perception. It's one of the core principles of gestalt psychology.

## Example

When two lines meet at a station, drawing each one straight through the junction keeps the eye on the same line past the crossing. If the lines bend at the station, people easily mistake the other line that runs straight on for the same one.

Source: Google Maps Help — https://support.google.com/maps

## When to use

- Showing ordered information such as steps, schedules or delivery status.
- Drawing lines that cross each other, such as a transit map or a chart.
- Following values along one line in a chart.

## When not to use

- The line is only decoration and says nothing about order.
- Mixing a different group into one line.

## Accessibility

- Build step lists with ol so the order is read.
- Mark the current step with aria-current="step".

## Alternatives

- [Law of Closure](law-of-closure.md) — Making a shape with gaps or a cut-off edge read as one whole.
- [Stepper / Step Indicator](stepper.md) — Showing steps with an actual component.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/law-of-continuity)
