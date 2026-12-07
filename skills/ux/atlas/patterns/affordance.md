# Affordance · 어포던스

- Slug: `affordance` · Kind: concept · Category: `ux-laws` (UX laws)
- Summary: The shape and structure of a control suggest what you can do with it.
- Summary (ko): 생긴 모양과 구조 자체가 무엇을 할 수 있는지 알려 준다

Originally the action possibilities between an object and a person; in digital UI it usually refers to perceived affordance—where raised surfaces, tracks, or knobs suggest how to interact without extra explanation.

## Origin

Psychologist James J. Gibson coined it in 1977 for the possibilities for action an environment offers, and Don Norman brought it into design. In digital UI, it most often refers to perceived affordance—when an element's shape itself suggests how to use it.

## Example

A round thumb on the progress bar shows at a glance that viewers can grab and drag it. Leaving only a thin line makes the bar look read-only even if clicking still seeks.

Source: YouTube Help — https://support.google.com/youtube

## When to use

- Shaping interactive controls such as buttons, links, and sliders so their form signals how to operate them.
- Telling what can be pressed from what can't in a flat design.
- Introducing a new way of interacting for the first time.

## When not to use

- Dressing up something that can't be pressed as a button.
- Giving something a shape that doesn't match what it does, for decoration.

## Accessibility

- Give the same role as the look with elements such as button and a.
- Make everything pressable take keyboard focus with a visible focus indicator.

## Alternatives

- [Signifier](signifier.md) — Adding explicit marks, icons, or labels when shape alone cannot reveal the action.
- [Fitts's Law](fitts-law.md) — Deciding the size and distance of what to press.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/affordance)
