# Progressive Disclosure · 점진적 공개

- Slug: `progressive-disclosure` · Kind: concept · Category: `ux-laws` (UX laws)
- Summary: Show only what is needed now, and reveal the rest on demand.
- Summary (ko): 지금 필요한 것만 보여 주고 나머지는 필요할 때 연다

Progressive disclosure surfaces essential choices first while keeping advanced or not-yet-relevant options hidden until needed, reducing cognitive load without removing expert controls.

## Origin

Formulated in the 1980s by IBM researchers John M. Carroll and Mary Beth Rosson in studies of training interfaces for novices, then popularized as a core UI principle by Apple and Nielsen Norman Group.

## Example

The macOS Print sheet starts with only frequent controls like printer and copies, keeping duplex printing and scaling folded away until someone opens advanced options.

Source: Apple macOS User Guide — https://support.apple.com

## When to use

- Separating everyday defaults from rarely used advanced options.
- Hiding conditional options that are not relevant until a prerequisite choice is made.
- Splitting dense forms or settings into stages so newcomers are not overwhelmed.

## When not to use

- Hiding critical facts users must see up front, such as fees, pricing, or how to cancel.
- Burying frequent actions so deeply that people struggle to find them.
- Expert workflows where users must compare all controls side by side on one screen.

## Accessibility

- Pair the toggle button with aria-expanded and aria-controls.
- Remove collapsed or irrelevant conditional options from the DOM or mark them hidden so keyboard and screen-reader users skip them.
- Label the trigger specifically (such as Advanced options) rather than vague text like More.
- Place conditionally revealed inputs directly below the control that triggered them to avoid jarring layout jumps.

## Alternatives

- [Disclosure](disclosure.md) — Expanding a single block of supporting details or advanced settings.
- [Hick's Law](hicks-law.md) — Cutting the number of visible options to speed up decisions.
- [Tesler's Law](teslers-law.md) — Having the system handle complexity automatically instead of hiding controls.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/progressive-disclosure)
