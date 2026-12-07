# Micro-interaction · 마이크로 인터랙션

- Slug: `micro-interaction` · Kind: component · Category: `motion` (Transitions and motion)
- Summary: A small, quick response at the moment of a press.
- Summary (ko): 누른 순간의 작고 빠른 반응

A micro-interaction is a small response to a single action, such as a save icon that dips, pops, and fills when pressed. It finishes within 300ms, and the result also stays as an icon and words, so missing the motion loses nothing.

## When to use

- Toggles pressed often, such as save or like.
- People need to know at once that the press registered.
- The result doesn't show anywhere else on screen.

## When not to use

- The same reaction would happen several times at once on one screen.
- Requests that must wait for a result (use a loading state).
- Long decorative animations that drag on to show off the brand.

## Accessibility

- Announce the on state with aria-pressed, and the text changes from Save to Saved too.
- The icon is decorative, so it's aria-hidden, and the button's name comes from the text.
- The pop effect is skipped with reduced motion.
- The effect finishes within 320ms, so it doesn't block the next input.

## Alternatives

- [Toggle Button](toggle-button.md) — The button itself that keeps its pressed state.
- [Bounce](bounce.md) — Drawing the eye to a change somewhere else.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/micro-interaction)
