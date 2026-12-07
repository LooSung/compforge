# Bottom Sheet · 바텀시트

- Slug: `bottom-sheet` · Kind: component · Category: `overlay` (Overlays)
- Summary: A task panel that slides up from the bottom of the screen.
- Summary (ko): 화면 아래에서 올라오는 작업 패널
- Compare: [Bottom Sheet / Drawer](../comparisons/bottom-sheet-drawer.md), [Modal Dialog / Bottom Sheet](../comparisons/modal-dialog-bottom-sheet.md)

A bottom sheet raises a panel from the bottom edge with a few choices or next actions. The options sit within thumb reach, so people can pick quickly on mobile and return to the screen they were on.

## Origin

Named for a sheet of paper rising from the bottom of the screen. Google's Material Design defined the term.

## When to use

- People choose one of a few options, such as a sort order or who to share with.
- You gather actions for an item (edit, delete, share) while keeping the current screen.
- You want choices within easier reach than the top of a mobile screen.

## When not to use

- It needs a long multi-step input or long text.
- You must get confirmation for something that can't be undone.
- It's a menu used with a mouse on a wide screen (a dropdown menu opens closer).

## Accessibility

- Open it with the native &lt;dialog> showModal() to trap focus in the panel and make the background inert.
- Connect the title with aria-labelledby so screen readers announce the panel's purpose first.
- Esc, a tap on the backdrop, or a visible close button all close it, so swiping isn't the only way.
- The rising animation turns off with prefers-reduced-motion.

## Alternatives

- [Modal Dialog](modal-dialog.md) — When people should focus on an important decision and its effect.
- [Drawer](drawer.md) — Long filters or details from the side of the screen.
- [Dropdown Menu](dropdown-menu.md) — A list of actions right under a button on desktop.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/bottom-sheet)
