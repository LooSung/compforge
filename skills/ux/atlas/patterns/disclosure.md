# Disclosure · 디스클로저

- Slug: `disclosure` · Kind: component · Category: `disclosure` (Disclosure)
- Summary: Opening and closing a single block.
- Summary (ko): 한 덩어리만 펼치고 접기

A disclosure is the simplest way to open and close content: press one title to show or hide what's under it. Folding away information people rarely need keeps the screen light.

## When to use

- Content people look at only when needed, such as extra explanations or detailed conditions.
- Content that comes in pairs, such as one question and its answer.
- You hide advanced settings.

## When not to use

- There are several of the same kind (use an accordion).
- Most people must see the content.
- The content is too short to need folding.

## Accessibility

- The title is a button inside an h3 with aria-expanded and aria-controls.
- Folded content is hidden, so it's skipped by Tab and screen readers.
- The arrow icon is decorative, so it's aria-hidden.
- With plain HTML, details and summary do the same job.

## Alternatives

- [Accordion](accordion.md) — Folding several together.
- [Read More](read-more.md) — Shortening the end of a long text.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/disclosure)
