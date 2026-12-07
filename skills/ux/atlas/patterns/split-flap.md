# Split Flap · 스플릿 플랩

- Slug: `split-flap` · Kind: component · Category: `text-motion` (Text motion)
- Summary: Text that flips cell by cell like a departure board.
- Summary (ko): 칸마다 글자가 넘어가며 바뀌는 안내판

A split flap changes text the way airport and station departure boards do: each cell flips through several characters and stops. Cells stop from left to right, so the new text arrives in reading order.

## Origin

The name comes from mechanical boards in stations and airports, where thin flaps split in half fell over to change the text.

## When to use

- Short values of a fixed length, such as departure times or rankings.
- When the change itself should stand out.
- Event screens with a retro mood.

## When not to use

- Sentences whose length keeps changing.
- Live values that change every few seconds (the eye gets no rest).
- Errors and warnings people must read at once.

## Accessibility

- Screen readers get the whole text at once via sr-only text.
- The flipping cells are aria-hidden.
- With reduced motion, the new text shows at once.

## Alternatives

- [Text Scramble](text-scramble.md) — Letters scrambling without cells.
- [Count Up](count-up.md) — Showing a number grow.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/split-flap)
