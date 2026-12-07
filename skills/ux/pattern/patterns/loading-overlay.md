# Loading Overlay · 로딩 오버레이

- Slug: `loading-overlay` · Kind: component · Category: `loading` (Loading)
- Summary: Loading that blocks a whole area.
- Summary (ko): 영역 전체를 막는 로딩

A loading overlay covers an area with a translucent layer while it saves and blocks input. It prevents values from changing midway and buttons from being pressed twice, and says what's in progress.

## When to use

- Forms where changing values while saving would tangle the result.
- Several controls in one area must be blocked at once.
- The task finishes within a few seconds.

## When not to use

- You'd block the whole page (cover only the area that needs it).
- Long tasks (use a progress notice and let people do other things).
- Only one button needs blocking (disabling it and a status message are enough).

## Accessibility

- Put inert on the covered content to block clicks, focus, and assistive technology.
- Give the area aria-busy, and put the "Saving" message in a role="status" outside the inert part.
- When it's done, announce the result ("Saved") as status.
- Transitions and rotation turn off with reduced motion.

## Alternatives

- [Progress Toast](progress-toast.md) — People can do other things during the task.
- [Spinner](spinner.md) — Showing the state of only a button or small area.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/loading-overlay)
