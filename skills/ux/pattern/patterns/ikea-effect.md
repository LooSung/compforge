# IKEA Effect · 이케아 효과

- Slug: `ikea-effect` · Kind: concept · Category: `habit-motivation` (Habit and motivation)
- Summary: People value what they help shape.
- Summary (ko): 직접 손대어 만든 결과물에 더 큰 애착을 느낀다

Even a couple of lightweight customization choices create ownership and attachment compared with an identical fixed screen.

## Origin

Named in 2011 by Michael Norton and colleagues after finding people value self-assembled IKEA furniture higher than identical pre-built pieces.

## Example

Starting from a ready component and letting users tweak color and corner radius in two clicks creates immediate ownership without facing a blank canvas.

Source: Figma Help Center — https://help.figma.com

## When to use

- Dashboard widget layouts, onboarding interest pickers, and theme or profile customization.
- Templates where one or two small choices produce a personal result.
- Building early engagement without heavy setup friction.

## When not to use

- Forcing complex configuration on a blank screen before users see value.
- Adding unnecessary customization steps to fast tasks like checkout or reporting.
- Omitting a clear way to reset back to defaults.

## Accessibility

- Give every color and shape toggle button aria-pressed and a text label.
- Announce preview updates in role="status".
- Keep every customization control keyboard accessible.
- Provide a straightforward reset option.

## Alternatives

- [Endowment Effect](endowment-effect.md) — Valuing something higher simply from owning it rather than assembling it.
- [Profile Setup](profile-setup.md) — Light first-run personalization choices.
- [Default Effect](default-effect.md) — Providing a good out-of-the-box starting state.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/ikea-effect)
