# Drawer · 드로어

- Slug: `drawer` · Kind: component · Category: `overlay` (Overlays)
- Summary: A panel that slides in from the edge of the screen.
- Summary (ko): 화면 가장자리에서 밀려 나오는 작업 패널
- Compare: [Bottom Sheet / Drawer](../comparisons/bottom-sheet-drawer.md)

A drawer opens a panel from the edge of the screen for filters, details, or longer input while the current screen stays in place.

## Origin

Like a desk drawer, it slides out from the side of the screen and back in. It spread when Google's Material Design named it the navigation drawer.

## When to use

- People adjust several items, such as filters or settings, and apply them at once.
- You want to show the details of a selected item while keeping the list.
- The form is too long for a modal.

## When not to use

- You only need a simple yes or no.
- People need to keep using the panel and the page at the same time.
- You'd hide the main navigation even outside mobile.

## Accessibility

- Open it as a modal &lt;dialog> to trap focus in the panel and make the background inert.
- It closes with a clear close button (with aria-label), Esc, or a click on the backdrop.
- Connect the title with aria-labelledby so screen readers announce the panel's purpose.
- Use draft values until Apply, making it clear that closing discards the changes.

## Alternatives

- [Modal Dialog](modal-dialog.md) — A short, important decision.
- [Accordion](accordion.md) — Settings opened within the page.
- [Bottom Sheet](bottom-sheet.md) — Choices handled with one hand on mobile.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/drawer)
