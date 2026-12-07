# Fitts's Law · 피츠의 법칙

- Slug: `fitts-law` · Kind: concept · Category: `ux-laws` (UX laws)
- Summary: Large, near buttons are easy to press.
- Summary (ko): 크고 가까운 버튼이 누르기 쉽다

Fitts's law says the larger and closer a target is, the faster and more accurately it can be pressed. Make frequently used main buttons large and place them where a finger or cursor reaches easily.

## Origin

Named after research published in 1954 by the American psychologist Paul Fitts, an aviation psychologist who studied cockpit controls for the US Air Force.

## Example

Alongside the tiny corner play button on the bottom bar, the YouTube player puts a large play control in the center and wide 10-second skip zones on either side so you can hit the main actions without aiming carefully.

Source: YouTube Help Center — https://support.google.com/youtube

## When to use

- You set the size and position of main buttons, such as pay or send.
- You consider the area the thumb reaches on mobile.
- You enlarge the touch area of small icon buttons.

## When not to use

- You'd make risky buttons such as delete large and close.
- You'd make every button large until the hierarchy disappears.
- You'd push them against the screen edge where they clash with other gestures.

## Accessibility

- Touch areas are at least 24px, with 44px or more recommended (WCAG 2.5.8).
- Make main buttons real buttons.
- Don't use small text links for main actions.
- Leave space between buttons to prevent mis-taps.

## Alternatives

- [Tap](tap.md) — 44px touch areas.
- [Sticky Action Bar](sticky-action-bar.md) — Fixing the main action at the bottom.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/fitts-law)
