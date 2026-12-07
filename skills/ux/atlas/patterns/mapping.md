# Mapping · 매핑

- Slug: `mapping` · Kind: concept · Category: `ux-laws` (UX laws)
- Summary: Lay controls out the same way as the things they control.
- Summary (ko): 조작 버튼을 다루는 대상과 같은 배치로 놓는다

The principle of matching the layout of controls to the layout of what they affect. When switches sit where the lights are, nobody has to memorise which button turns on what.

## Origin

Don Norman explained natural mapping in his 1988 book The Design of Everyday Things using stove knobs. When the knobs are laid out like the burners, people turn the right one without instructions.

## Example

With volume on a horizontal bar that grows to the right, the direction of the hand matches the direction of the change, so nobody has to learn it.

Source: Spotify Support — https://support.spotify.com

## When to use

- The things being controlled are spread across a screen or a space.
- Changing values tied to space, such as direction, size or order.
- Handling several devices or areas on one screen.

## When not to use

- Lining up controls in an order unrelated to the real layout.
- Up and down run opposite to the way the value grows.

## Accessibility

- Put the location in the name of controls told apart by position, such as "Window light".
- Match the screen order and keyboard order to the real layout.

## Alternatives

- [Jakob's Law](jakobs-law.md) — Following a familiar layout.
- [Law of Proximity](law-of-proximity.md) — Showing pairs by placing them close together.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/mapping)
