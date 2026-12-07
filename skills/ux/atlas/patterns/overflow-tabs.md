# Overflow Tabs · 넘치는 탭 접기

- Slug: `overflow-tabs` · Kind: component · Category: `disclosure` (Disclosure)
- Summary: Moving trailing tabs into a More button when space runs out.
- Summary (ko): 자리가 모자라면 뒤쪽 탭을 더 보기로 옮기기

Overflow tabs keep as many leading tabs as fit in the row and move the rest into a More button. When people pick a tab from it, the button takes that tab's name and selected underline, so they never lose track of where they are.

## Origin

Responsive navigation that keeps the most important links and moves the rest into a More menu as the screen narrows is called Priority+ navigation; overflow tabs apply the same idea to a tab row.

## When to use

- Tabs sit in an area whose width people can change, such as a panel or side sheet.
- Leading tabs are used often and trailing ones rarely, so folding some of them away is acceptable.
- Every destination must open in a single choice without scrolling sideways.

## When not to use

- There are many tabs used about equally often, and hiding any makes them hard to find (consider scrollable tabs).
- There are only two or three tabs, which fit even on narrow screens.
- What you are folding away is a list of actions, not tabs (use a dropdown menu).

## Accessibility

- Keep visible tabs as tab elements inside role="tablist", and the More button outside it as a plain button with aria-expanded.
- When the selected tab is inside More, rename the button, for example "More, Activity selected", so the current location is announced.
- Mark the current tab in the More list with aria-current, and return focus to the More button after a choice.
- Close the list with Escape, and let ←/→ move between the visible tabs in the row.

## Alternatives

- [Scrollable Tabs](scrollable-tabs.md) — Keeping every tab in one row and letting people scroll sideways.
- [Dropdown Menu](dropdown-menu.md) — Folding away actions to run rather than views to switch to.
- [Tabs](tabs.md) — There is enough room for every tab to stay visible.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/overflow-tabs)
