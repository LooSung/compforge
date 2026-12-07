# FAB · 플로팅 액션 버튼

- Slug: `fab` · Kind: component · Category: `button` (Buttons and states)
- Summary: The main action, floating above the screen.
- Summary (ko): 화면 위에 떠 있는 주요 동작
- Compare: [Edit / Compose](../comparisons/edit-compose.md), [Floating Action Button / Sticky Action Bar](../comparisons/floating-action-button-sticky-action-bar.md)

A floating action button stays in a corner of the screen while people scroll. Scrolling down shrinks it to an icon so it covers less content, and scrolling up shows its name again.

## Origin

Short for floating action button, a name Google gave it when it announced Material Design in 2014. It means the main action button floating above the screen.

## When to use

- The screen has one main action, such as composing an email or a post.
- People need to press it right away even while browsing a long list.
- Mobile screens.

## When not to use

- There are several actions (use a toolbar or menu).
- It would cover important content.
- Wide desktop screens (a header button is enough).

## Accessibility

- Keep the same name with aria-label even when only the icon remains.
- Add bottom padding so the last list item isn't hidden under the button.
- The keyboard focus ring stays visible over the shadow.
- The shrinking transition responds only to scroll direction, so it doesn't flicker.

## Alternatives

- [Button](button.md) — A main button fixed within the screen.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/fab)
