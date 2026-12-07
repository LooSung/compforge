# Loading Button · 로딩 버튼

- Slug: `loading-button` · Kind: component · Category: `button` (Buttons and states)
- Summary: Shows work in progress after a press, then success or failure.
- Summary (ko): 누른 뒤 처리 중을 알리고 결과에 따라 성공, 실패로 전환

A loading button shows that work is in progress right where it was pressed, then changes to success or failure when it's done. People see the result in the button, and it can't be pressed twice while working.

## When to use

- Actions that wait for a response, such as saving or paying.
- The same request must not be sent twice.
- You want to show the result right by the button.

## When not to use

- Work that takes more than a few seconds (use a progress toast).
- The result changes the whole screen (report it on the new screen).
- Light actions that needn't wait for a response (use an optimistic update).

## Accessibility

- While working, use aria-disabled and aria-busy instead of disabled so focus stays on the button.
- Announce the status (Saving, Saved) with role="status".
- Change the state in words along with the icon, not color alone.
- Set a minimum width so the button doesn't resize when its state changes.

## Alternatives

- [Progress Toast](progress-toast.md) — Long-running work.
- [Optimistic UI](optimistic-ui.md) — When the result can be shown first.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/loading-button)
