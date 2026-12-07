# Speed Dial · 스피드 다이얼

- Slug: `speed-dial` · Kind: component · Category: `button` (Buttons and states)
- Summary: A floating button that fans out a few actions.
- Summary (ko): 플로팅 버튼을 누르면 펼쳐지는 작은 동작 목록

A speed dial fans out a few related actions above a floating button when it is pressed. The big button turns into a close button, and picking an action folds them back.

## When to use

- There are two to four ways to create something, such as writing a post or uploading a photo.
- Gathering several actions under one create button without covering the screen.
- Keeping actions at the bottom right, within thumb reach on phones.

## When not to use

- There is only one main action (a single floating button is enough).
- More than five actions (use a bottom sheet).
- Hiding frequent actions behind an extra tap.

## Accessibility

- Give the icon-only main button a name such as "Create" and aria-expanded.
- Show text labels with the fanned-out actions so icons are not guesswork.
- When Esc or picking an action closes it, focus returns to the main button.

## Alternatives

- [FAB](fab.md) — There is only one main action.
- [Bottom Sheet](bottom-sheet.md) — Many actions, or actions that need a description.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/speed-dial)
